"use strict";

const vscode = require("vscode");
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
  { label: "/design", description: "Create a new website or app from scratch", prompt: "/design Build me a distinctive, responsive website with visual color previews and smooth animations." },
  { label: "/redesign", description: "Redesign existing frontend safely (0 backend edits)", prompt: "/redesign Make my existing frontend look premium with Frontend Preservation Mode ON." },
  { label: "/animate", description: "Add or improve animations by desired feel", prompt: "/animate Add smooth, interruptible Apple-style animations respecting prefers-reduced-motion." },
  { label: "/palette", description: "Generate >=3 coordinated palettes with visual preview", prompt: "/palette Generate 3 coordinated, WCAG-checked color palettes with visual UI previews for: " },
  { label: "/from-screenshot", description: "Extract colors/vibe/layout locally from a screenshot", prompt: "/from-screenshot Analyze my reference image locally and ask whether to borrow A (colors only), B (vibe), or C (layout)." },
  { label: "/explore-styles", description: "Compare 3-4 contrasting visual directions before coding", prompt: "/explore-styles Show me 3 contrasting visual directions and color previews before we build." },
  { label: "/critique", description: "Plain-English visual, UX, and anti-AI-slop review", prompt: "/critique Review this frontend and list the top visual, usability, contrast, and layout problems." },
  { label: "/polish", description: "Audit and polish spacing, type, states, and mobile", prompt: "/polish Review and polish my frontend across typography, spacing, contrast, states, and mobile." },
  { label: "/responsive", description: "Upgrade 360px-1440px mobile and desktop responsiveness", prompt: "/responsive Fix and upgrade the mobile (360px/390px), tablet (768px), and desktop layouts." },
  { label: "/profile", description: "View, save, or safely update .design/profile.json", prompt: "/profile Show or save my approved design preferences in .design/profile.json (never overwrite without approval)." }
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
        animationStyle: prof.animation && prof.animation.primaryStyle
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
      installed.push(".cursor/skills/", ".cursor/rules/");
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

// ---------- Extension Activation ----------

function activate(context) {
  const bundleRoot = getBundleRoot(context);

  // 1. Setup Workspace Command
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
          { label: "Cursor", value: "cursor", description: ".cursor/skills + .cursor/rules/*.mdc" },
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
      const items = setupWorkspaceForTarget(bundleRoot, root, picked.value);
      vscode.window.showInformationMessage(`Installed Design Skills into workspace: ${items.join(", ")}`);
    })
  );

  // 2. Quick Command Prompt Launcher
  context.subscriptions.push(
    vscode.commands.registerCommand("designSkills.quickPrompt", async () => {
      const picked = await vscode.window.showQuickPick(QUICK_COMMANDS, {
        placeHolder: "Choose a Design Skills quick command (copies prompt to clipboard)"
      });
      if (!picked) return;
      await vscode.env.clipboard.writeText(picked.prompt);
      vscode.window.showInformationMessage(`Copied "${picked.label}" prompt to clipboard — paste it into your AI chat!`);
    })
  );

  // 3. Frontend & Backend Boundary Inspector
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

  // 4. Native WCAG 2.2 Contrast Checker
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

  // 5. .design Profile Viewer & Wizard (with strict overwrite protection)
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
          "An approved .design/profile.json already exists. Open it or explicitly approve replacing it?",
          "Open profile.json",
          "Replace (Approve Overwrite)"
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

      const profile = {
        schemaVersion: "1.0",
        projectName: path.basename(root),
        visualDirection: direction,
        palette: {
          name: "Custom Approved Palette",
          mode: "light-with-dark-option",
          tokens: {
            "--color-primary": primary.toUpperCase(),
            "--color-background": "#F7F5F0",
            "--color-surface": "#FFFFFF",
            "--color-text-primary": "#141B18",
            "--color-text-secondary": "#48544E",
            "--color-border": "#DDD7CB",
            "--color-focus": primary.toUpperCase(),
            "--color-danger": "#B91C1C"
          }
        },
        animation: { primaryStyle: anim, intensity, respectReducedMotion: true },
        responsive: { priority: "balanced", viewports: [360, 390, 768, 1024, 1440] },
        frontendPreservation: { enabled: true },
        approvedByUser: true,
        updatedAt: new Date().toISOString()
      };
      fs.mkdirSync(path.dirname(profileFile), { recursive: true });
      fs.writeFileSync(profileFile, JSON.stringify(profile, null, 2) + "\n", "utf8");
      const doc = await vscode.workspace.openTextDocument(profileFile);
      await vscode.window.showTextDocument(doc);
      vscode.window.showInformationMessage("Saved .design/profile.json — future pages will reuse these choices automatically.");
    })
  );

  // 6. Optional GitHub Copilot Language Model Tools (guarded safely for cross-editor compatibility)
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
