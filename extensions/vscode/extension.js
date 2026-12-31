"use strict";

const vscode = require("vscode");
const crypto = require("crypto");
const fs = require("fs");
const path = require("path");

const PROHIBITED_DIRS = new Set([
  "api", "server", "backend", "prisma", "drizzle", "migrations",
  "controllers", "services", "models", "entities", "repositories",
  "db", "database", "terraform", "k8s", "helm", "infra"
]);

const IGNORE_DIRS = new Set([
  ".git", "node_modules", ".next", ".nuxt", ".svelte-kit", ".astro",
  "dist", "build", "out", "__pycache__", ".pytest_cache", ".venv", "venv"
]);

const FRONTEND_EXTS = new Set([
  ".html", ".htm", ".css", ".scss", ".sass", ".less",
  ".jsx", ".tsx", ".vue", ".svelte", ".astro", ".svg"
]);

const QUICK_COMMANDS = [
  { id: "design", label: "/design", description: "Create a new website or app from scratch", prompt: "/design Build me a distinctive, responsive website with visual color previews and smooth animations." },
  { id: "redesign", label: "/redesign", description: "Redesign existing frontend safely (0 backend edits)", prompt: "/redesign Make my existing frontend look premium with Frontend Preservation Mode ON." },
  { id: "animate", label: "/animate", description: "Add or improve animations by desired feel", prompt: "/animate Add smooth, interruptible Apple-style animations respecting prefers-reduced-motion." },
  { id: "palette", label: "/palette", description: "Generate >=3 coordinated palettes with visual preview", prompt: "/palette Generate 3 coordinated, WCAG-checked color palettes with visual UI previews for: " },
  { id: "from-screenshot", label: "/from-screenshot", description: "Extract colors/vibe/layout locally from a screenshot", prompt: "/from-screenshot Analyze my reference image locally and ask whether to borrow A (colors only), B (vibe), or C (layout)." },
  { id: "explore-styles", label: "/explore-styles", description: "Compare 3-4 contrasting visual directions before coding", prompt: "/explore-styles Show me 3 contrasting visual directions and color previews before we build." },
  { id: "critique", label: "/critique", description: "Plain-English visual, UX, and anti-AI-slop review", prompt: "/critique Review this frontend and list the top visual, usability, contrast, and layout problems." },
  { id: "polish", label: "/polish", description: "Audit and polish spacing, type, states, and mobile", prompt: "/polish Review and polish my frontend across typography, spacing, contrast, states, and mobile." },
  { id: "responsive", label: "/responsive", description: "Upgrade 360px-1440px mobile and desktop responsiveness", prompt: "/responsive Fix and upgrade the mobile (360px/390px), tablet (768px), and desktop layouts." },
  { id: "profile", label: "/profile", description: "View, save, or safely update .design/profile.json", prompt: "/profile Show or save my approved design preferences in .design/profile.json (never overwrite without approval)." }
];

// ---------- Pure-JS WCAG 2.2 Contrast Math ----------

function parseHex(raw) {
  const cleaned = String(raw || "").trim().replace(/^#/, "");
  if (/^[0-9a-fA-F]{3}$/.test(cleaned)) {
    const exp = cleaned.split("").map((c) => c + c).join("");
    return [parseInt(exp.slice(0, 2), 16), parseInt(exp.slice(2, 4), 16), parseInt(exp.slice(4, 6), 16)];
  }
  if (/^[0-9a-fA-F]{6}$/.test(cleaned)) {
    return [parseInt(cleaned.slice(0, 2), 16), parseInt(cleaned.slice(2, 4), 16), parseInt(cleaned.slice(4, 6), 16)];
  }
  return null;
}

function rgbToHex([r, g, b]) {
  return "#" + [r, g, b].map((n) => Math.max(0, Math.min(255, Math.round(n))).toString(16).padStart(2, "0")).join("").toUpperCase();
}

function channelLum(c) {
  const s = c / 255;
  return s <= 0.04045 ? s / 12.92 : Math.pow((s + 0.055) / 1.055, 2.4);
}

function relLuminance([r, g, b]) {
  return 0.2126 * channelLum(r) + 0.7152 * channelLum(g) + 0.0722 * channelLum(b);
}

function contrastRatio(fg, bg) {
  const l1 = relLuminance(fg);
  const l2 = relLuminance(bg);
  return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
}

function rgbToHsl([r, g, b]) {
  r /= 255; g /= 255; b /= 255;
  const max = Math.max(r, g, b), min = Math.min(r, g, b);
  let h = 0, s = 0;
  const l = (max + min) / 2;
  if (max !== min) {
    const d = max - min;
    s = l > 0.5 ? d / (2 - max - min) : d / (max + min);
    switch (max) {
      case r: h = (g - b) / d + (g < b ? 6 : 0); break;
      case g: h = (b - r) / d + 2; break;
      case b: h = (r - g) / d + 4; break;
    }
    h /= 6;
  }
  return [h, s, l];
}

function hslToRgb([h, s, l]) {
  const hue2rgb = (p, q, t) => {
    if (t < 0) t += 1;
    if (t > 1) t -= 1;
    if (t < 1 / 6) return p + (q - p) * 6 * t;
    if (t < 1 / 2) return q;
    if (t < 2 / 3) return p + (q - p) * (2 / 3 - t) * 6;
    return p;
  };
  let r, g, b;
  if (s === 0) {
    r = g = b = l;
  } else {
    const q = l < 0.5 ? l * (1 + s) : l + s - l * s;
    const p = 2 * l - q;
    r = hue2rgb(p, q, h + 1 / 3);
    g = hue2rgb(p, q, h);
    b = hue2rgb(p, q, h - 1 / 3);
  }
  return [Math.round(r * 255), Math.round(g * 255), Math.round(b * 255)];
}

function suggestPassingFg(fg, bg, target = 4.5) {
  if (contrastRatio(fg, bg) >= target) return rgbToHex(fg);
  const [h, s, l] = rgbToHsl(fg);
  const dirs = relLuminance(bg) > 0.5 ? [-1, 1] : [1, -1];
  let best = null;
  let bestDist = 999;
  for (const dir of dirs) {
    for (let i = 1; i <= 200; i++) {
      const candL = l + dir * (i / 200);
      if (candL < 0 || candL > 1) break;
      const cand = hslToRgb([h, s, candL]);
      if (contrastRatio(cand, bg) >= target) {
        const dist = Math.abs(candL - l);
        if (dist < bestDist) {
          bestDist = dist;
          best = cand;
        }
        break;
      }
    }
  }
  if (best) return rgbToHex(best);
  return contrastRatio([0, 0, 0], bg) >= contrastRatio([255, 255, 255], bg) ? "#000000" : "#FFFFFF";
}

function evaluateContrast(fgStr, bgStr, target = 4.5) {
  const fg = parseHex(fgStr);
  const bg = parseHex(bgStr);
  if (!fg || !bg) {
    return { error: "Please provide valid #HEX colors (e.g. #0F6B52 and #F7F5F0)." };
  }
  const ratio = Math.round(contrastRatio(fg, bg) * 100) / 100;
  const passed = ratio >= target;
  return {
    foreground: rgbToHex(fg),
    background: rgbToHex(bg),
    ratio,
    aaLargeUi: ratio >= 3.0,
    aaNormal: ratio >= 4.5,
    aaaNormal: ratio >= 7.0,
    target,
    passed,
    suggestedForeground: passed ? null : suggestPassingFg(fg, bg, target)
  };
}

function calibrateProfileTokens(primaryHex) {
  const bg = [247, 245, 240];
  let p = parseHex(primaryHex) || [15, 107, 82];
  // Step 1: Ensure >= 3.0:1 UI/link contrast against light ivory canvas
  p = parseHex(suggestPassingFg(p, bg, 3.0)) || p;
  // Step 2: Ensure >= 4.5:1 button text contrast simultaneously
  let fg = [255, 255, 255];
  if (contrastRatio([5, 32, 24], p) >= 4.5 && contrastRatio([5, 32, 24], p) > contrastRatio(fg, p)) {
    fg = [5, 32, 24];
  } else if (contrastRatio(fg, p) < 4.5) {
    p = parseHex(suggestPassingFg(p, fg, 4.5)) || p;
  }
  const [h, s, l] = rgbToHsl(p);
  const hover = hslToRgb([h, s, Math.max(0.1, l - 0.07)]);
  const focus = parseHex(suggestPassingFg(p, bg, 3.0)) || p;
  return {
    "--color-primary": rgbToHex(p),
    "--color-primary-hover": rgbToHex(hover),
    "--color-primary-foreground": rgbToHex(fg),
    "--color-background": "#F7F5F0",
    "--color-surface": "#FFFFFF",
    "--color-surface-elevated": "#FFFDF9",
    "--color-muted": "#ECE8DF",
    "--color-text-primary": "#141B18",
    "--color-text-secondary": "#48544E",
    "--color-border": "#DDD7CB",
    "--color-focus": rgbToHex(focus),
    "--color-danger": "#B91C1C"
  };
}

function formatTokensCss(projectName, tokens) {
  const lines = [`/* Generated by Design Skills Studio for ${projectName} */`, ":root {"];
  for (const [k, v] of Object.entries(tokens)) lines.push(`  ${k}: ${v};`);
  lines.push("}", "");
  return lines.join("\n");
}

// ---------- Workspace Inspection & Bundle Helpers ----------

function getWorkspaceRoot() {
  const folders = vscode.workspace.workspaceFolders;
  return folders && folders.length > 0 ? folders[0].uri.fsPath : null;
}

function getBundleRoot(context) {
  const bundled = path.join(context.extensionPath, "bundle");
  if (fs.existsSync(path.join(bundled, "skills"))) return bundled;
  const repoRoot = path.resolve(context.extensionPath, "..", "..");
  if (fs.existsSync(path.join(repoRoot, "skills"))) return repoRoot;
  return context.extensionPath;
}

function copyDirRecursive(src, dest) {
  if (!fs.existsSync(src)) return;
  fs.mkdirSync(dest, { recursive: true });
  for (const entry of fs.readdirSync(src, { withFileTypes: true })) {
    const srcPath = path.join(src, entry.name);
    const destPath = path.join(dest, entry.name);
    if (entry.isDirectory()) {
      copyDirRecursive(srcPath, destPath);
    } else {
      fs.copyFileSync(srcPath, destPath);
    }
  }
}

function inspectWorkspace(root) {
  const report = {
    root,
    frameworks: [],
    styling: [],
    animationLibraries: [],
    designProfile: { exists: false, path: ".design/profile.json" },
    frontendPreservationMode: true,
    safeFrontendCount: 0,
    prohibitedBackendFiles: []
  };

  const pkgPath = path.join(root, "package.json");
  if (fs.existsSync(pkgPath)) {
    try {
      const pkg = JSON.parse(fs.readFileSync(pkgPath, "utf8"));
      const deps = Object.assign({}, pkg.dependencies, pkg.devDependencies, pkg.peerDependencies);
      const fwMap = { next: "Next.js", react: "React", vue: "Vue", nuxt: "Nuxt", svelte: "Svelte", "@sveltejs/kit": "SvelteKit", astro: "Astro", "@angular/core": "Angular" };
      const stMap = { tailwindcss: "Tailwind CSS", sass: "Sass/SCSS", "styled-components": "styled-components", "@emotion/react": "Emotion" };
      const anMap = { motion: "Motion.dev", "framer-motion": "Framer Motion", gsap: "GSAP", three: "Three.js", "lottie-web": "Lottie Web", lenis: "Lenis" };
      for (const [k, label] of Object.entries(fwMap)) if (deps[k]) report.frameworks.push(label);
      for (const [k, label] of Object.entries(stMap)) if (deps[k]) report.styling.push(label);
      for (const [k, label] of Object.entries(anMap)) if (deps[k]) report.animationLibraries.push(`${label} (${deps[k]})`);
    } catch (_) {
      // Ignore malformed package.json gracefully
    }
  }

  const profilePath = path.join(root, ".design", "profile.json");
  if (fs.existsSync(profilePath)) {
    try {
      const prof = JSON.parse(fs.readFileSync(profilePath, "utf8"));
      report.designProfile = {
        exists: true,
        path: ".design/profile.json",
        projectName: prof.projectName,
        visualDirection: prof.visualDirection,
        paletteName: prof.palette && prof.palette.name,
        primaryColor: prof.palette && prof.palette.tokens && prof.palette.tokens["--color-primary"],
        animationStyle: prof.animation && prof.animation.primaryStyle,
        intensity: prof.animation && prof.animation.intensity
      };
    } catch (_) {
      report.designProfile = { exists: true, path: ".design/profile.json", error: "Invalid JSON" };
    }
  }

  function walk(dir) {
    let entries = [];
    try { entries = fs.readdirSync(dir, { withFileTypes: true }); } catch (_) { return; }
    for (const entry of entries) {
      if (IGNORE_DIRS.has(entry.name)) continue;
      const full = path.join(dir, entry.name);
      if (entry.isDirectory()) {
        walk(full);
      } else {
        const rel = path.relative(root, full).replace(/\\/g, "/");
        const parts = rel.toLowerCase().split("/");
        const name = entry.name.toLowerCase();
        const ext = path.extname(name);
        const isProhibited =
          parts.slice(0, -1).some((p) => PROHIBITED_DIRS.has(p)) ||
          name.startsWith(".env") ||
          name.startsWith("dockerfile") ||
          name.startsWith("docker-compose") ||
          name === "schema.prisma" ||
          name === "middleware.ts" ||
          name === "middleware.js" ||
          name === "route.ts" ||
          name === "route.js" ||
          [".sql", ".prisma", ".go", ".rs", ".java", ".rb", ".php"].includes(ext);

        if (isProhibited) {
          if (report.prohibitedBackendFiles.length < 60) report.prohibitedBackendFiles.push(rel);
        } else if (FRONTEND_EXTS.has(ext) || name.startsWith("tailwind.config")) {
          report.safeFrontendCount += 1;
        }
      }
    }
  }
  walk(root);
  return report;
}

function setupWorkspaceForTarget(bundleRoot, workspaceRoot, target) {
  const skillsSrc = path.join(bundleRoot, "skills");
  const commandsSrc = path.join(bundleRoot, "commands");
  const agentsSrc = path.join(bundleRoot, "AGENTS.md");
  const editorsSrc = path.join(bundleRoot, "editors");
  const installed = [];

  const copyAgentsIfMissing = () => {
    const dest = path.join(workspaceRoot, "AGENTS.md");
    if (!fs.existsSync(dest) && fs.existsSync(agentsSrc)) {
      fs.copyFileSync(agentsSrc, dest);
      installed.push("AGENTS.md");
    }
  };

  const targets = target === "all"
    ? ["vscode-copilot", "cursor", "windsurf", "claude-code", "codex", "cline", "roo-code", "jetbrains", "zed"]
    : [target];

  for (const t of targets) {
    if (t === "vscode-copilot") {
      copyDirRecursive(skillsSrc, path.join(workspaceRoot, ".github", "skills"));
      installed.push(".github/skills/");
      const copilotSrc = path.join(editorsSrc, "vscode-copilot", "copilot-instructions.md");
      const copilotDest = path.join(workspaceRoot, ".github", "copilot-instructions.md");
      if (fs.existsSync(copilotSrc) && !fs.existsSync(copilotDest)) {
        fs.mkdirSync(path.dirname(copilotDest), { recursive: true });
        fs.copyFileSync(copilotSrc, copilotDest);
        installed.push(".github/copilot-instructions.md");
      }
    } else if (t === "cursor") {
      copyDirRecursive(skillsSrc, path.join(workspaceRoot, ".cursor", "skills"));
      copyDirRecursive(path.join(editorsSrc, "cursor", "rules"), path.join(workspaceRoot, ".cursor", "rules"));
      copyDirRecursive(commandsSrc, path.join(workspaceRoot, ".cursor", "commands"));
      installed.push(".cursor/skills/", ".cursor/rules/", ".cursor/commands/");
    } else if (t === "windsurf") {
      copyDirRecursive(skillsSrc, path.join(workspaceRoot, ".windsurf", "skills"));
      copyDirRecursive(path.join(editorsSrc, "windsurf", "rules"), path.join(workspaceRoot, ".windsurf", "rules"));
      installed.push(".windsurf/skills/", ".windsurf/rules/");
    } else if (t === "claude-code") {
      copyDirRecursive(skillsSrc, path.join(workspaceRoot, ".claude", "skills"));
      copyDirRecursive(commandsSrc, path.join(workspaceRoot, ".claude", "commands"));
      installed.push(".claude/skills/", ".claude/commands/");
    } else if (t === "codex") {
      copyDirRecursive(skillsSrc, path.join(workspaceRoot, ".agents", "skills"));
      copyAgentsIfMissing();
      installed.push(".agents/skills/");
    } else if (t === "cline") {
      copyDirRecursive(path.join(editorsSrc, "cline"), path.join(workspaceRoot, ".clinerules"));
      copyDirRecursive(skillsSrc, path.join(workspaceRoot, ".agents", "skills"));
      installed.push(".clinerules/", ".agents/skills/");
    } else if (t === "roo-code") {
      copyDirRecursive(path.join(editorsSrc, "roo-code"), path.join(workspaceRoot, ".roo", "rules"));
      copyDirRecursive(skillsSrc, path.join(workspaceRoot, ".agents", "skills"));
      installed.push(".roo/rules/", ".agents/skills/");
    } else if (t === "jetbrains") {
      const junieSrc = path.join(editorsSrc, "jetbrains", "junie-guidelines.md");
      const junieDest = path.join(workspaceRoot, ".junie", "guidelines.md");
      if (fs.existsSync(junieSrc) && !fs.existsSync(junieDest)) {
        fs.mkdirSync(path.dirname(junieDest), { recursive: true });
        fs.copyFileSync(junieSrc, junieDest);
        installed.push(".junie/guidelines.md");
      }
      copyDirRecursive(skillsSrc, path.join(workspaceRoot, ".agents", "skills"));
      copyAgentsIfMissing();
    } else if (t === "zed") {
      copyAgentsIfMissing();
      copyDirRecursive(skillsSrc, path.join(workspaceRoot, ".agents", "skills"));
      installed.push(".agents/skills/");
    }
  }
  return Array.from(new Set(installed));
}

async function saveProfileSafely(root, opts) {
  const parsedPrimary = parseHex(opts.primary);
  if (!parsedPrimary) {
    vscode.window.showErrorMessage("Please enter a valid #HEX color (e.g. #0F6B52).");
    return false;
  }
  const profileFile = path.join(root, ".design", "profile.json");
  const tokensFile = path.join(root, ".design", "tokens.css");
  if (fs.existsSync(profileFile)) {
    const decision = await vscode.window.showWarningMessage(
      "An approved .design/profile.json already exists. Approve overwriting it?",
      { modal: true },
      "Approve Overwrite"
    );
    if (decision !== "Approve Overwrite") {
      return false;
    }
  }
  const tokens = calibrateProfileTokens(rgbToHex(parsedPrimary));
  const projectName = opts.projectName || path.basename(root);
  const profile = {
    schemaVersion: "1.0",
    projectName,
    visualDirection: opts.direction || "editorial",
    palette: {
      name: "Approved Palette",
      mode: "light-with-dark-option",
      tokens
    },
    animation: {
      primaryStyle: opts.animation || "Apple-inspired Fluid Motion",
      intensity: opts.intensity || "balanced",
      respectReducedMotion: true
    },
    responsive: { priority: "balanced", viewports: [360, 390, 768, 1024, 1440] },
    frontendPreservation: { enabled: true },
    approvedByUser: true,
    updatedAt: new Date().toISOString()
  };
  try {
    fs.mkdirSync(path.dirname(profileFile), { recursive: true });
    fs.writeFileSync(profileFile, JSON.stringify(profile, null, 2) + "\n", "utf8");
    fs.writeFileSync(tokensFile, formatTokensCss(projectName, tokens), "utf8");
    vscode.window.showInformationMessage("Saved .design/profile.json and synced .design/tokens.css.");
    return true;
  } catch (err) {
    vscode.window.showErrorMessage(`Could not save .design/profile.json: ${err.message}`);
    return false;
  }
}

async function sendPromptToChatOrClipboard(prompt) {
  await vscode.env.clipboard.writeText(prompt);
  try {
    await vscode.commands.executeCommand("workbench.action.chat.open", { query: prompt });
    return;
  } catch (_) {
    // Editor does not expose workbench.action.chat.open; clipboard copy already succeeded.
  }
  vscode.window.showInformationMessage("Prompt copied to clipboard — paste it directly into your AI chat!");
}

// ---------- Interactive Webview UI (Sidebar + Full Panel) ----------

function renderStudioWebviewHtml(webview, initialReport) {
  const nonce = crypto.randomBytes(16).toString("hex");
  const safeJson = JSON.stringify(initialReport || null).replace(/</g, "\\u003c");

  return `<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src ${webview.cspSource} 'unsafe-inline'; script-src 'nonce-${nonce}';" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Design Skills Studio</title>
  <style>
    :root {
      --bg: var(--vscode-sideBar-background, #121B18);
      --card: var(--vscode-editor-background, #192420);
      --fg: var(--vscode-foreground, #ECF3F0);
      --muted: var(--vscode-descriptionForeground, #A7B7B0);
      --border: var(--vscode-panel-border, rgba(128,128,128,0.28));
      --btn-bg: var(--vscode-button-background, #0F6B52);
      --btn-fg: var(--vscode-button-foreground, #FFFFFF);
      --btn-sec-bg: var(--vscode-button-secondaryBackground, rgba(128,128,128,0.18));
      --btn-sec-fg: var(--vscode-button-secondaryForeground, var(--fg));
      --input-bg: var(--vscode-input-background, rgba(128,128,128,0.12));
      --input-fg: var(--vscode-input-foreground, var(--fg));
      --focus: var(--vscode-focusBorder, #34D399);
    }
    * { box-sizing: border-box; }
    body { margin: 0; padding: 12px; font-family: var(--vscode-font-family, system-ui, sans-serif); font-size: 13px; color: var(--fg); background: var(--bg); line-height: 1.45; }
    .stack { display: grid; gap: 12px; }
    .card { background: var(--card); border: 1px solid var(--border); border-radius: 8px; padding: 12px; display: grid; gap: 9px; }
    h2 { margin: 0; font-size: 12px; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); }
    .row { display: flex; gap: 6px; flex-wrap: wrap; align-items: center; }
    .grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; }
    .badge { font-size: 11px; padding: 2px 7px; border-radius: 4px; border: 1px solid var(--border); color: var(--muted); font-family: var(--vscode-editor-font-family, monospace); }
    .badge-ok { color: #34D399; border-color: rgba(52,211,153,0.45); }
    label { display: grid; gap: 4px; font-size: 11.5px; color: var(--muted); }
    input[type="text"], select, textarea { width: 100%; padding: 6px 8px; border-radius: 5px; border: 1px solid var(--border); background: var(--input-bg); color: var(--input-fg); font: inherit; }
    input[type="color"] { width: 34px; height: 30px; padding: 1px; border: 1px solid var(--border); border-radius: 5px; background: transparent; cursor: pointer; }
    input:focus-visible, select:focus-visible, textarea:focus-visible, button:focus-visible { outline: 2px solid var(--focus); outline-offset: 1px; }
    button { padding: 7px 10px; border-radius: 5px; border: 1px solid transparent; font: inherit; font-weight: 600; cursor: pointer; }
    .btn-primary { background: var(--btn-bg); color: var(--btn-fg); }
    .btn-sec { background: var(--btn-sec-bg); color: var(--btn-sec-fg); border-color: var(--border); }
    .mode-btn { text-align: left; padding: 8px; background: transparent; color: var(--fg); border: 1px solid var(--border); border-radius: 6px; display: grid; gap: 2px; }
    .mode-btn small { color: var(--muted); font-weight: 400; font-size: 11px; }
    .mode-btn.active { border-color: var(--focus); background: rgba(128,128,128,0.12); }
    .preview-box { border-radius: 6px; padding: 10px; border: 1px solid var(--border); display: grid; gap: 6px; }
    .ratio-line { font-family: var(--vscode-editor-font-family, monospace); font-size: 11.5px; font-variant-numeric: tabular-nums; }
  </style>
</head>
<body>
  <div class="stack">
    <section class="card">
      <h2>Workspace Safety</h2>
      <div class="row" id="ws-badges"></div>
      <div class="grid2">
        <button type="button" class="btn-primary" id="btn-setup">Setup Editor</button>
        <button type="button" class="btn-sec" id="btn-inspect">Inspect Report</button>
      </div>
    </section>

    <section class="card">
      <h2>Quick Prompt Builder</h2>
      <div class="grid2" id="mode-grid"></div>
      <label>Visual Direction
        <select id="sel-style">
          <option value="Surprise me">Surprise me</option>
          <option value="editorial" selected>Editorial</option>
          <option value="minimal">Minimal</option>
          <option value="apple-inspired">Apple-inspired</option>
          <option value="cinematic">Cinematic</option>
          <option value="playful">Playful</option>
          <option value="luxury">Luxury</option>
          <option value="brutalist">Brutalist</option>
          <option value="futuristic">Futuristic</option>
        </select>
      </label>
      <label>Animation Feel
        <select id="sel-anim">
          <option>Apple-inspired Fluid Motion</option>
          <option>Cinematic Scroll Storytelling</option>
          <option>Playful &amp; Expressive</option>
          <option>Editorial &amp; Kinetic Typography</option>
          <option>Minimal &amp; Subtle</option>
          <option>Functional Micro-interactions</option>
          <option>No Motion / Reduced Motion</option>
        </select>
      </label>
      <label>What are you building or improving?
        <input id="inp-goal" type="text" placeholder="e.g. Clean analytics dashboard or bakery site" />
      </label>
      <div class="grid2">
        <button type="button" class="btn-primary" id="btn-send-prompt">Send / Copy Prompt</button>
        <button type="button" class="btn-sec" id="btn-surprise">Surprise Me</button>
      </div>
    </section>

    <section class="card">
      <h2>Live Palette &amp; WCAG Contrast</h2>
      <div class="row">
        <input type="color" id="col-primary" value="#0F6B52" aria-label="Primary color picker" />
        <input type="text" id="hex-primary" value="#0F6B52" maxlength="7" style="flex:1" aria-label="Primary color hex" />
        <button type="button" class="btn-sec" id="btn-autofix">Auto-Fix</button>
      </div>
      <div class="preview-box" id="color-preview"></div>
      <div class="ratio-line" id="contrast-line"></div>
      <div class="grid2">
        <button type="button" class="btn-sec" id="btn-copy-css">Copy CSS</button>
        <button type="button" class="btn-primary" id="btn-save-profile">Save .design</button>
      </div>
    </section>
  </div>

  <script nonce="${nonce}">
    (function () {
      const vscode = acquireVsCodeApi();
      const wsReport = ${safeJson};
      const modes = [
        { id: "design", cmd: "/design", name: "Create Site", hint: "New website/app" },
        { id: "redesign", cmd: "/redesign", name: "Redesign", hint: "0 backend edits" },
        { id: "animate", cmd: "/animate", name: "Animations", hint: "Feel-first motion" },
        { id: "from-screenshot", cmd: "/from-screenshot", name: "Screenshot", hint: "Scope A / B / C" },
        { id: "explore-styles", cmd: "/explore-styles", name: "Explore", hint: "3-4 directions" },
        { id: "polish", cmd: "/polish", name: "Audit & Polish", hint: "Mobile & a11y" }
      ];
      let activeMode = modes[0];

      // Workspace badges
      const wsBadges = document.getElementById("ws-badges");
      const addBadge = (text, ok) => {
        const s = document.createElement("span");
        s.className = "badge" + (ok ? " badge-ok" : "");
        s.textContent = text;
        wsBadges.appendChild(s);
      };
      addBadge("Preservation: ON", true);
      if (wsReport) {
        addBadge("Frontend: " + wsReport.safeFrontendCount, false);
        addBadge("Protected Backend: " + wsReport.prohibitedBackendFiles.length, false);
        addBadge(wsReport.designProfile && wsReport.designProfile.exists ? ".design saved" : "No .design yet", !!(wsReport.designProfile && wsReport.designProfile.exists));
      } else {
        addBadge("Open a folder to scan", false);
      }

      // Modes
      const modeGrid = document.getElementById("mode-grid");
      modes.forEach((m) => {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "mode-btn" + (m.id === activeMode.id ? " active" : "");
        btn.innerHTML = "<strong>" + m.name + "</strong><small>" + m.hint + "</small>";
        btn.addEventListener("click", () => {
          activeMode = m;
          modeGrid.querySelectorAll(".mode-btn").forEach((b, i) => b.classList.toggle("active", modes[i].id === m.id));
        });
        modeGrid.appendChild(btn);
      });

      // Contrast helpers
      function parseHex(h) {
        const c = String(h || "").trim().replace(/^#/, "");
        if (!/^[0-9a-fA-F]{6}$/.test(c)) return null;
        return [parseInt(c.slice(0, 2), 16), parseInt(c.slice(2, 4), 16), parseInt(c.slice(4, 6), 16)];
      }
      function lum(rgb) {
        const f = (v) => { const s = v / 255; return s <= 0.04045 ? s / 12.92 : Math.pow((s + 0.055) / 1.055, 2.4); };
        return 0.2126 * f(rgb[0]) + 0.7152 * f(rgb[1]) + 0.0722 * f(rgb[2]);
      }
      function ratio(a, b) {
        const l1 = lum(a), l2 = lum(b);
        return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
      }

      const colPicker = document.getElementById("col-primary");
      const hexInput = document.getElementById("hex-primary");
      const previewBox = document.getElementById("color-preview");
      const contrastLine = document.getElementById("contrast-line");

      function updateColorPreview() {
        const rgb = parseHex(hexInput.value);
        if (!rgb) {
          contrastLine.textContent = "Enter a 6-digit #HEX color.";
          return;
        }
        const hex = "#" + hexInput.value.trim().replace(/^#/, "").toUpperCase();
        colPicker.value = hex;
        const onWhite = ratio([255, 255, 255], rgb);
        const onDark = ratio([5, 32, 24], rgb);
        const btnFg = onWhite >= onDark ? "#FFFFFF" : "#052018";
        const bestRatio = Math.max(onWhite, onDark);
        const bgRatio = ratio(rgb, [247, 245, 240]);

        previewBox.style.background = "#F7F5F0";
        previewBox.style.color = "#141B18";
        previewBox.innerHTML =
          '<strong style="font-size:12px">Card Preview on Warm Ivory</strong>' +
          '<div style="display:flex;gap:6px;align-items:center">' +
          '<span style="background:' + hex + ';color:' + btnFg + ';padding:5px 10px;border-radius:5px;font-weight:600;font-size:11.5px">Primary CTA</span>' +
          '<span style="border:1px solid #DDD7CB;padding:5px 10px;border-radius:5px;font-size:11.5px">Secondary</span>' +
          '</div>';
        contrastLine.textContent = "CTA " + bestRatio.toFixed(2) + ":1 (" + (bestRatio >= 4.5 ? "AA PASS" : "FAIL") + ") · On ivory " + bgRatio.toFixed(2) + ":1";
      }

      colPicker.addEventListener("input", () => { hexInput.value = colPicker.value.toUpperCase(); updateColorPreview(); });
      hexInput.addEventListener("input", updateColorPreview);
      if (wsReport && wsReport.designProfile && wsReport.designProfile.primaryColor) {
        hexInput.value = wsReport.designProfile.primaryColor;
      }
      updateColorPreview();

      document.getElementById("btn-setup").addEventListener("click", () => vscode.postMessage({ type: "setupWorkspace" }));
      document.getElementById("btn-inspect").addEventListener("click", () => vscode.postMessage({ type: "inspectFrontend" }));
      document.getElementById("btn-autofix").addEventListener("click", () => vscode.postMessage({ type: "autofixContrast", hex: hexInput.value }));
      document.getElementById("btn-copy-css").addEventListener("click", () => vscode.postMessage({ type: "copyCss", hex: hexInput.value }));
      document.getElementById("btn-save-profile").addEventListener("click", () => vscode.postMessage({
        type: "saveProfile",
        direction: document.getElementById("sel-style").value,
        primary: hexInput.value,
        animation: document.getElementById("sel-anim").value
      }));
      document.getElementById("btn-surprise").addEventListener("click", () => {
        const seeds = ["#0F6B52", "#16324F", "#B4532A", "#6E4B23"];
        hexInput.value = seeds[Math.floor(Math.random() * seeds.length)];
        document.getElementById("sel-style").value = "Surprise me";
        updateColorPreview();
      });
      document.getElementById("btn-send-prompt").addEventListener("click", () => {
        const goal = document.getElementById("inp-goal").value.trim() || "my frontend interface";
        const style = document.getElementById("sel-style").value;
        const anim = document.getElementById("sel-anim").value;
        const prompt = activeMode.cmd + " " + goal +
          " | Direction: " + style +
          " | Seed color: " + hexInput.value + " (show 3 visual palette previews)" +
          " | Animation: " + anim + " (respect prefers-reduced-motion)" +
          " | Keep Frontend Preservation Mode ON (0 backend edits).";
        vscode.postMessage({ type: "sendPrompt", prompt });
      });

      window.addEventListener("message", (event) => {
        const msg = event.data || {};
        if (msg.type === "setHex" && msg.hex) {
          hexInput.value = msg.hex;
          updateColorPreview();
        }
      });
    })();
  </script>
</body>
</html>`;
}

function wireWebviewMessages(webview) {
  webview.onDidReceiveMessage(async (msg) => {
    if (!msg || typeof msg !== "object") return;
    if (msg.type === "setupWorkspace") {
      await vscode.commands.executeCommand("designSkills.setupWorkspace");
    } else if (msg.type === "inspectFrontend") {
      await vscode.commands.executeCommand("designSkills.inspectFrontend");
    } else if (msg.type === "sendPrompt" && msg.prompt) {
      await sendPromptToChatOrClipboard(String(msg.prompt));
    } else if (msg.type === "autofixContrast") {
      const tokens = calibrateProfileTokens(msg.hex);
      webview.postMessage({ type: "setHex", hex: tokens["--color-primary"] });
      vscode.window.showInformationMessage(`Calibrated primary to ${tokens["--color-primary"]} (WCAG AA contrast verified).`);
    } else if (msg.type === "copyCss") {
      const tokens = calibrateProfileTokens(msg.hex);
      const root = getWorkspaceRoot();
      await vscode.env.clipboard.writeText(formatTokensCss(root ? path.basename(root) : "Project", tokens));
      vscode.window.showInformationMessage("Copied WCAG-checked CSS :root tokens to clipboard.");
    } else if (msg.type === "saveProfile") {
      const root = getWorkspaceRoot();
      if (!root) {
        vscode.window.showWarningMessage("Open a workspace folder first to save .design/profile.json.");
        return;
      }
      await saveProfileSafely(root, {
        direction: msg.direction === "Surprise me" ? "editorial" : msg.direction,
        primary: msg.primary,
        animation: msg.animation,
        intensity: "balanced"
      });
    }
  });
}

// ---------- Extension Activation ----------

function activate(context) {
  const bundleRoot = getBundleRoot(context);

  // 0. Activity Bar Sidebar Studio View
  const studioProvider = {
    resolveWebviewView(webviewView) {
      webviewView.webview.options = { enableScripts: true };
      const root = getWorkspaceRoot();
      const report = root ? inspectWorkspace(root) : null;
      webviewView.webview.html = renderStudioWebviewHtml(webviewView.webview, report);
      wireWebviewMessages(webviewView.webview);
    }
  };
  context.subscriptions.push(
    vscode.window.registerWebviewViewProvider("designSkills.studioView", studioProvider)
  );

  // 1. Open Full Visual Studio Panel in an Editor Tab
  context.subscriptions.push(
    vscode.commands.registerCommand("designSkills.openStudio", () => {
      const panel = vscode.window.createWebviewPanel(
        "designSkills.studioPanel",
        "Design Skills Studio",
        vscode.ViewColumn.One,
        { enableScripts: true, retainContextWhenHidden: true }
      );
      const root = getWorkspaceRoot();
      const report = root ? inspectWorkspace(root) : null;
      panel.webview.html = renderStudioWebviewHtml(panel.webview, report);
      wireWebviewMessages(panel.webview);
    })
  );

  // 2. Setup Workspace Command
  context.subscriptions.push(
    vscode.commands.registerCommand("designSkills.setupWorkspace", async () => {
      const root = getWorkspaceRoot();
      if (!root) {
        vscode.window.showWarningMessage("Open a workspace folder first to install Design Skills.");
        return;
      }
      const picked = await vscode.window.showQuickPick(
        [
          { label: "VS Code + GitHub Copilot", value: "vscode-copilot", description: ".github/skills + copilot-instructions.md" },
          { label: "Cursor", value: "cursor", description: ".cursor/skills + .cursor/rules/*.mdc + commands" },
          { label: "Windsurf", value: "windsurf", description: ".windsurf/skills + .windsurf/rules" },
          { label: "Claude Code", value: "claude-code", description: ".claude/skills + .claude/commands" },
          { label: "OpenAI Codex / Universal AGENTS.md", value: "codex", description: ".agents/skills + AGENTS.md" },
          { label: "Cline", value: "cline", description: ".clinerules + .agents/skills" },
          { label: "Roo Code", value: "roo-code", description: ".roo/rules + .agents/skills" },
          { label: "JetBrains (Junie / AI Assistant)", value: "jetbrains", description: ".junie/guidelines.md + .agents/skills" },
          { label: "Zed Editor", value: "zed", description: "AGENTS.md + .agents/skills" },
          { label: "All Supported Editors", value: "all", description: "Install adapters for every editor above" }
        ],
        { placeHolder: "Select the editor(s) to set up in this workspace" }
      );
      if (!picked) return;
      try {
        const items = setupWorkspaceForTarget(bundleRoot, root, picked.value);
        vscode.window.showInformationMessage(`Installed Design Skills into workspace: ${items.join(", ")}`);
      } catch (err) {
        vscode.window.showErrorMessage(`Workspace setup failed: ${err.message}`);
      }
    })
  );

  // 3. Quick Command Prompt Launcher
  context.subscriptions.push(
    vscode.commands.registerCommand("designSkills.quickPrompt", async () => {
      const picked = await vscode.window.showQuickPick(QUICK_COMMANDS, {
        placeHolder: "Choose a Design Skills quick command"
      });
      if (!picked) return;
      await sendPromptToChatOrClipboard(picked.prompt);
    })
  );

  // 4. Frontend & Backend Boundary Inspector
  context.subscriptions.push(
    vscode.commands.registerCommand("designSkills.inspectFrontend", async () => {
      const root = getWorkspaceRoot();
      if (!root) {
        vscode.window.showWarningMessage("Open a workspace folder first to inspect frontend boundaries.");
        return;
      }
      const report = inspectWorkspace(root);
      const md = [
        `# Frontend & Backend Boundary Inspection`,
        ``,
        `- **Workspace**: \`${report.root}\``,
        `- **Frontend Preservation Mode**: **ON by default**`,
        `- **Frameworks**: ${report.frameworks.join(", ") || "None detected"}`,
        `- **Styling**: ${report.styling.join(", ") || "None detected"}`,
        `- **Animation Libraries**: ${report.animationLibraries.join(", ") || "None installed (prefer Pure CSS or 1 library)"}`,
        `- **Saved \`.design/\` Profile**: ${report.designProfile.exists ? `Found (${report.designProfile.visualDirection || "custom"}) — never overwrite without approval` : "None found"}`,
        `- **Safe Frontend Files**: ${report.safeFrontendCount}`,
        `- **Strictly Prohibited Backend / Infra Files**: ${report.prohibitedBackendFiles.length}`,
        ``,
        ...(report.prohibitedBackendFiles.length > 0
          ? ["## Strictly Prohibited Files (DO NOT MODIFY)", ...report.prohibitedBackendFiles.map((f) => `- \`${f}\``)]
          : ["_No prohibited backend files detected in this workspace._"])
      ].join("\n");
      const doc = await vscode.workspace.openTextDocument({ content: md, language: "markdown" });
      await vscode.window.showTextDocument(doc, { preview: true });
    })
  );

  // 5. Native WCAG 2.2 Contrast Checker
  context.subscriptions.push(
    vscode.commands.registerCommand("designSkills.checkContrast", async () => {
      const fg = await vscode.window.showInputBox({ prompt: "Foreground HEX color", value: "#0F6B52", placeHolder: "#0F6B52" });
      if (!fg) return;
      const bg = await vscode.window.showInputBox({ prompt: "Background HEX color", value: "#F7F5F0", placeHolder: "#F7F5F0" });
      if (!bg) return;
      const res = evaluateContrast(fg, bg, 4.5);
      if (res.error) {
        vscode.window.showErrorMessage(res.error);
        return;
      }
      const badge = res.aaaNormal ? "AAA PASS" : (res.aaNormal ? "AA PASS" : (res.aaLargeUi ? "AA Large/UI only" : "FAIL"));
      const hint = res.suggestedForeground ? ` Try ${res.suggestedForeground} to pass AA 4.5:1.` : "";
      vscode.window.showInformationMessage(`WCAG 2.2 Contrast (${res.foreground} on ${res.background}): ${res.ratio}:1 — ${badge}.${hint}`);
    })
  );

  // 6. .design Profile Viewer & Wizard (with strict overwrite protection & calibrated WCAG tokens)
  context.subscriptions.push(
    vscode.commands.registerCommand("designSkills.manageProfile", async () => {
      const root = getWorkspaceRoot();
      if (!root) {
        vscode.window.showWarningMessage("Open a workspace folder first to manage .design/profile.json.");
        return;
      }
      const profileFile = path.join(root, ".design", "profile.json");
      if (fs.existsSync(profileFile)) {
        const choice = await vscode.window.showInformationMessage(
          "An approved .design/profile.json already exists. Open it or create a replacement?",
          "Open profile.json",
          "Replace Existing"
        );
        if (!choice) return;
        if (choice === "Open profile.json") {
          const doc = await vscode.workspace.openTextDocument(profileFile);
          await vscode.window.showTextDocument(doc);
          return;
        }
      }
      const direction = await vscode.window.showQuickPick(
        ["minimal", "editorial", "apple-inspired", "cinematic", "playful", "luxury", "brutalist", "futuristic"],
        { placeHolder: "Choose a visual direction" }
      );
      if (!direction) return;
      const primary = await vscode.window.showInputBox({ prompt: "Primary brand HEX color", value: "#0F6B52" });
      if (!primary) return;
      const anim = await vscode.window.showQuickPick(
        [
          "Apple-inspired Fluid Motion",
          "Cinematic Scroll Storytelling",
          "Playful & Expressive",
          "Editorial & Kinetic Typography",
          "Minimal & Subtle",
          "Functional Micro-interactions",
          "No Motion / Reduced Motion"
        ],
        { placeHolder: "Choose how animations should feel" }
      );
      if (!anim) return;
      const intensity = await vscode.window.showQuickPick(["subtle", "balanced", "expressive"], {
        placeHolder: "Choose animation intensity"
      });
      if (!intensity) return;

      const saved = await saveProfileSafely(root, { direction, primary, animation: anim, intensity });
      if (saved) {
        const doc = await vscode.workspace.openTextDocument(profileFile);
        await vscode.window.showTextDocument(doc);
      }
    })
  );

  // 7. Optional GitHub Copilot Language Model Tools (guarded safely for cross-editor compatibility)
  if (vscode.lm && typeof vscode.lm.registerTool === "function") {
    const asTextResult = (obj) => new vscode.LanguageModelToolResult([new vscode.LanguageModelTextPart(JSON.stringify(obj, null, 2))]);

    context.subscriptions.push(
      vscode.lm.registerTool("designSkills_checkContrast", {
        invoke: async (options) => {
          const { foreground, background, target } = options.input || {};
          return asTextResult(evaluateContrast(foreground, background, target || 4.5));
        }
      }),
      vscode.lm.registerTool("designSkills_inspectFrontend", {
        invoke: async () => {
          const root = getWorkspaceRoot();
          return asTextResult(root ? inspectWorkspace(root) : { error: "No workspace folder open." });
        }
      }),
      vscode.lm.registerTool("designSkills_getDesignProfile", {
        invoke: async () => {
          const root = getWorkspaceRoot();
          if (!root) return asTextResult({ exists: false, error: "No workspace folder open." });
          const p = path.join(root, ".design", "profile.json");
          if (!fs.existsSync(p)) return asTextResult({ exists: false });
          return asTextResult({ exists: true, profile: JSON.parse(fs.readFileSync(p, "utf8")) });
        }
      })
    );
  }
}

function deactivate() {}

module.exports = { activate, deactivate };
