"use strict";

(function () {
  // ---------- Domain Data ----------

  const WORKING_MODES = [
    { id: "design", cmd: "/design", title: "Create New Website", desc: "Start fresh with visual previews", skills: "discovery · color · creative-direction · website/app · visual-qa" },
    { id: "redesign", cmd: "/redesign", title: "Redesign Safely", desc: "Frontend-only upgrade (0 backend edits)", skills: "frontend-preservation · discovery · color · ui · visual-qa" },
    { id: "animate", cmd: "/animate", title: "Add Animations", desc: "Feel-first smooth motion & a11y", skills: "animation-director · advanced-web-animation · performance · accessible-motion" },
    { id: "screenshot", cmd: "/from-screenshot", title: "Screenshot to Design", desc: "Borrow colors, vibe, or structure", skills: "screenshot-to-design-system · color-intelligence · ui" },
    { id: "explore", cmd: "/explore-styles", title: "Explore Visual Styles", desc: "Compare 3-4 looks before coding", skills: "creative-direction · color-intelligence · style presets" },
    { id: "polish", cmd: "/polish", title: "Audit & Polish", desc: "Fix mobile, contrast & AI clichés", skills: "anti-ai-slop · frontend-visual-qa · responsive · contrast" }
  ];

  const PROJECT_TYPES = [
    "Marketing website", "SaaS website / application", "AI product website",
    "Ecommerce store", "Enterprise application", "Admin dashboard",
    "Analytics dashboard", "Portfolio", "Agency website", "Personal website",
    "Corporate website", "Educational platform", "Healthcare interface",
    "Financial application", "Booking & reservation app", "Marketplace",
    "Documentation website", "Authentication & onboarding", "Internal business app",
    "Mobile-first web app", "Individual UI component"
  ];

  const STYLE_PRESETS = [
    { id: "surprise", label: "Surprise me" },
    { id: "minimal", label: "Minimal" },
    { id: "editorial", label: "Editorial" },
    { id: "apple-inspired", label: "Apple-inspired" },
    { id: "cinematic", label: "Cinematic" },
    { id: "playful", label: "Playful" },
    { id: "luxury", label: "Luxury" },
    { id: "brutalist", label: "Brutalist" },
    { id: "futuristic", label: "Futuristic" },
    { id: "hand-drawn", label: "Hand-Drawn (Opt-in)" },
    { id: "immersive", label: "3D Immersive (Opt-in)" }
  ];

  const MOTION_STYLES = [
    { id: "apple", name: "Style 1: Apple-inspired Fluid Motion", short: "Smooth springs, tactile press, interruptible drawers", engine: "CSS / Motion.dev" },
    { id: "cinematic", name: "Style 2: Cinematic Scroll Storytelling", short: "Scroll chapters, selective desktop pinning, dramatic pacing", engine: "GSAP ScrollTrigger (desktop) + CSS" },
    { id: "playful", name: "Style 3: Playful & Expressive", short: "Bouncy springs, elastic feedback, warm energy", engine: "Motion.dev / CSS springs" },
    { id: "editorial", name: "Style 4: Editorial & Kinetic Typography", short: "Masked headline reveals, poised magazine pacing", engine: "CSS Masks / GSAP SplitText" },
    { id: "minimal", name: "Style 5: Minimal & Subtle", short: "Quiet opacity and micro-shifts for enterprise & docs", engine: "Pure CSS (zero JS library)" },
    { id: "immersive", name: "Style 6: 3D & Immersive (Opt-in)", short: "Perspective depth / WebGL with automatic mobile fallback", engine: "Three.js / R3F (opt-in + fallback)" },
    { id: "micro", name: "Style 7: Functional Micro-interactions", short: "Snappy buttons, toggles, forms, toasts, and drawers", engine: "Pure CSS / existing library" },
    { id: "reduced", name: "Style 8: No Motion / Reduced Motion", short: "Accessibility-first instant or ultra-calm state cues", engine: "Pure CSS (instant / opacity)" }
  ];

  const EDITORS = [
    { id: "vscode", name: "VS Code + Copilot", badge: ".vsix + MCP", note: "Installs .github/skills, copilot-instructions.md, optional MCP, and supports the real .vsix extension." },
    { id: "cursor", name: "Cursor", badge: "Plugin + .mdc", note: "Installs .cursor/skills, .cursor/rules/*.mdc, slash commands, and optional .cursor/mcp.json." },
    { id: "windsurf", name: "Windsurf", badge: "Cascade + .vsix", note: "Installs .windsurf/skills and .windsurf/rules for Cascade; also supports the .vsix extension." },
    { id: "claude-code", name: "Claude Code", badge: "Marketplace", note: "Supports /plugin marketplace add + 10 native slash commands + .mcp.json." },
    { id: "antigravity", name: "Antigravity", badge: "Native Plugin", note: "Includes plugin.json, assets/logo.svg, rules/AGENTS.md, and all 15 skills." },
    { id: "codex", name: "OpenAI Codex", badge: "AGENTS.md", note: "Installs .agents/skills and root AGENTS.md (compatible with npx skills add)." },
    { id: "gemini-cli", name: "Gemini CLI", badge: "Extension", note: "Includes gemini-extension.json, GEMINI.md, and native MCP tool wiring." },
    { id: "jetbrains", name: "JetBrains IDEs", badge: "Junie + AI", note: "Installs .junie/guidelines.md, .aiassistant/rules/frontend-design.md, and .agents/skills." },
    { id: "cline", name: "Cline", badge: ".clinerules", note: "Installs .clinerules/frontend-design-orchestrator.md and .agents/skills." },
    { id: "roo-code", name: "Roo Code", badge: ".roo/rules", note: "Installs .roo/rules/frontend-design-orchestrator.md and .agents/skills." },
    { id: "zed", name: "Zed Editor", badge: ".rules + AGENTS", note: "Installs AGENTS.md, .rules, and .agents/skills." },
    { id: "opencode", name: "OpenCode", badge: "opencode.jsonc", note: "Installs opencode.jsonc, AGENTS.md, .agents/skills, and local MCP config." },
    { id: "neovim", name: "Neovim", badge: "Lua + MCP", note: "Installs Avante/CodeCompanion Lua config (.nvim-design-skills.lua) and .agents/skills." }
  ];

  // ---------- Pure JS WCAG 2.2 Color Engine ----------

  function escapeHtml(str) {
    return String(str == null ? "" : str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function parseHex(raw) {
    const clean = String(raw || "").trim().replace(/^#/, "");
    if (/^[0-9a-fA-F]{3}$/.test(clean)) {
      const e = clean.split("").map((c) => c + c).join("");
      return [parseInt(e.slice(0, 2), 16), parseInt(e.slice(2, 4), 16), parseInt(e.slice(4, 6), 16)];
    }
    if (/^[0-9a-fA-F]{6}$/.test(clean)) {
      return [parseInt(clean.slice(0, 2), 16), parseInt(clean.slice(2, 4), 16), parseInt(clean.slice(4, 6), 16)];
    }
    return null;
  }

  function rgbToHex(rgb) {
    return "#" + rgb.map((n) => Math.max(0, Math.min(255, Math.round(n))).toString(16).padStart(2, "0")).join("").toUpperCase();
  }

  function channelLum(c) {
    const s = c / 255;
    return s <= 0.04045 ? s / 12.92 : Math.pow((s + 0.055) / 1.055, 2.4);
  }

  function relLum(rgb) {
    return 0.2126 * channelLum(rgb[0]) + 0.7152 * channelLum(rgb[1]) + 0.0722 * channelLum(rgb[2]);
  }

  function contrastRatio(c1, c2) {
    const l1 = relLum(c1);
    const l2 = relLum(c2);
    return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
  }

  function rgbToHsl(rgb) {
    const r = rgb[0] / 255, g = rgb[1] / 255, b = rgb[2] / 255;
    const max = Math.max(r, g, b), min = Math.min(r, g, b);
    let h = 0, s = 0;
    const l = (max + min) / 2;
    if (max !== min) {
      const d = max - min;
      s = l > 0.5 ? d / (2 - max - min) : d / (max + min);
      if (max === r) h = (g - b) / d + (g < b ? 6 : 0);
      else if (max === g) h = (b - r) / d + 2;
      else h = (r - g) / d + 4;
      h /= 6;
    }
    return [h, s, l];
  }

  function hslToRgb(hsl) {
    let h = ((hsl[0] % 1) + 1) % 1;
    const s = Math.max(0, Math.min(1, hsl[1]));
    const l = Math.max(0, Math.min(1, hsl[2]));
    if (s === 0) {
      const v = Math.round(l * 255);
      return [v, v, v];
    }
    const q = l < 0.5 ? l * (1 + s) : l + s - l * s;
    const p = 2 * l - q;
    const f = (t) => {
      if (t < 0) t += 1;
      if (t > 1) t -= 1;
      if (t < 1 / 6) return p + (q - p) * 6 * t;
      if (t < 1 / 2) return q;
      if (t < 2 / 3) return p + (q - p) * (2 / 3 - t) * 6;
      return p;
    };
    return [Math.round(f(h + 1 / 3) * 255), Math.round(f(h) * 255), Math.round(f(h - 1 / 3) * 255)];
  }

  function ensureContrast(fg, bg, target) {
    if (contrastRatio(fg, bg) >= target) return fg;
    const [h, s, l] = rgbToHsl(fg);
    const dirs = relLum(bg) > 0.5 ? [-1, 1] : [1, -1];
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
    if (best) return best;
    return contrastRatio([0, 0, 0], bg) >= contrastRatio([255, 255, 255], bg) ? [0, 0, 0] : [255, 255, 255];
  }

  function buildCoordinatedPalettes(seedHex) {
    const seedRgb = parseHex(seedHex) || [15, 107, 82];
    const [h, s, l] = rgbToHsl(seedRgb);

    function makeOption(title, subtitle, mode, bg, surface, primaryRaw, accentRaw) {
      const isDark = mode === "dark";
      const [bh, bs, bl] = rgbToHsl(bg);
      const border = hslToRgb([bh, Math.min(bs, 0.14), isDark ? Math.min(0.88, bl + 0.16) : Math.max(0.12, bl - 0.13)]);
      const muted = hslToRgb([bh, Math.min(bs, 0.14), isDark ? Math.min(0.92, bl + 0.08) : Math.max(0.08, bl - 0.06)]);
      const tp = ensureContrast(ensureContrast(isDark ? [236, 243, 240] : [20, 27, 24], bg, 7.0), surface, 4.5);
      const ts = ensureContrast(ensureContrast(isDark ? [167, 183, 176] : [72, 84, 78], bg, 4.5), surface, 4.5);

      let primary = ensureContrast(primaryRaw, bg, 3.0);
      let primaryFg = isDark ? [5, 32, 24] : [255, 255, 255];
      const altFg = isDark ? [255, 255, 255] : [5, 32, 24];
      if (contrastRatio(altFg, primary) >= 4.5 && contrastRatio(altFg, primary) > contrastRatio(primaryFg, primary)) {
        primaryFg = altFg;
      } else if (contrastRatio(primaryFg, primary) < 4.5) {
        primary = ensureContrast(primary, primaryFg, 4.5);
      }
      const [ph, ps, pl] = rgbToHsl(primary);
      const primaryHover = hslToRgb([ph, ps, isDark ? Math.min(0.86, pl + 0.07) : Math.max(0.12, pl - 0.07)]);
      const focus = ensureContrast(primary, bg, 3.0);

      const tokens = {
        "--color-primary": rgbToHex(primary),
        "--color-primary-hover": rgbToHex(primaryHover),
        "--color-primary-foreground": rgbToHex(primaryFg),
        "--color-accent": rgbToHex(accentRaw),
        "--color-background": rgbToHex(bg),
        "--color-surface": rgbToHex(surface),
        "--color-muted": rgbToHex(muted),
        "--color-text-primary": rgbToHex(tp),
        "--color-text-secondary": rgbToHex(ts),
        "--color-border": rgbToHex(border),
        "--color-focus": rgbToHex(focus),
        "--color-danger": isDark ? "#F87171" : "#B91C1C"
      };
      return {
        title,
        subtitle,
        mode,
        tokens,
        ratios: {
          text: contrastRatio(tp, bg).toFixed(2),
          secondary: contrastRatio(ts, bg).toFixed(2),
          cta: contrastRatio(primaryFg, primary).toFixed(2)
        }
      };
    }

    return [
      makeOption(
        "Option 1: Warm Ivory Neutral",
        "Grounded warm paper surfaces paired with your brand hue for calm editorial clarity.",
        "light",
        [247, 245, 240],
        [255, 255, 255],
        hslToRgb([h, Math.max(0.32, s), Math.min(0.4, Math.max(0.24, l))]),
        hslToRgb([h + 0.11, Math.min(0.6, Math.max(0.35, s)), 0.44])
      ),
      makeOption(
        "Option 2: Institutional Cool Paper",
        "Crisp slate paper and cool structural borders suited to SaaS, analytics, and fintech.",
        "light",
        [245, 247, 250],
        [255, 255, 255],
        hslToRgb([h, Math.max(0.36, s), Math.min(0.38, Math.max(0.22, l))]),
        hslToRgb([h + 0.45, Math.min(0.62, Math.max(0.35, s)), 0.42])
      ),
      makeOption(
        "Option 3: Low-Glare Tinted Dark",
        "Stepped tinted-charcoal surfaces with lifted luminosity for dark-mode interfaces.",
        "dark",
        hslToRgb([h, 0.18, 0.06]),
        hslToRgb([h, 0.18, 0.10]),
        hslToRgb([h, Math.max(0.45, Math.min(0.78, s)), 0.60]),
        hslToRgb([h + 0.14, 0.55, 0.64])
      )
    ];
  }

  function formatCssTokens(option) {
    const lines = [`/* ${option.title} (${option.mode}) */`, ":root {"];
    for (const [k, v] of Object.entries(option.tokens)) {
      lines.push(`  ${k}: ${v};`);
    }
    lines.push("}");
    return lines.join("\n");
  }

  // ---------- Clipboard & Toast ----------

  let toastTimer = null;
  function showToast(msg) {
    const el = document.getElementById("studio-toast");
    if (!el) return;
    el.textContent = msg;
    el.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { el.hidden = true; }, 2600);
  }

  async function copyText(text, label) {
    try {
      if (navigator.clipboard && window.isSecureContext) {
        await navigator.clipboard.writeText(text);
        showToast(label || "Copied to clipboard");
        return;
      }
    } catch (_) {
      // Fall back to execCommand below
    }
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    try {
      document.execCommand("copy");
      showToast(label || "Copied to clipboard");
    } catch (_) {
      showToast("Copy blocked by browser — select text manually.");
    }
    document.body.removeChild(ta);
  }

  // ---------- Theme & Mobile Drawer ----------

  function initTheme() {
    const saved = localStorage.getItem("designSkillsStudioTheme");
    const prefersDark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
    const initial = saved || (prefersDark ? "dark" : "light");
    applyTheme(initial);

    const toggle = () => {
      const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
      localStorage.setItem("designSkillsStudioTheme", next);
      applyTheme(next);
    };
    document.getElementById("desktop-theme-btn").addEventListener("click", toggle);
    document.getElementById("mobile-theme-btn").addEventListener("click", toggle);
  }

  function applyTheme(mode) {
    document.documentElement.setAttribute("data-theme", mode);
    const btn = document.getElementById("desktop-theme-btn");
    if (btn) btn.textContent = mode === "dark" ? "Switch to Light Mode" : "Switch to Dark Mode";
  }

  function initNavigation() {
    const sidebar = document.getElementById("studio-sidebar");
    const backdrop = document.getElementById("sidebar-backdrop");
    const menuBtn = document.getElementById("mobile-menu-btn");
    const closeBtn = document.getElementById("sidebar-close-btn");

    const closeDrawer = () => {
      sidebar.classList.remove("open");
      backdrop.hidden = true;
      menuBtn.setAttribute("aria-expanded", "false");
    };
    const openDrawer = () => {
      sidebar.classList.add("open");
      backdrop.hidden = false;
      menuBtn.setAttribute("aria-expanded", "true");
    };

    menuBtn.addEventListener("click", openDrawer);
    closeBtn.addEventListener("click", closeDrawer);
    backdrop.addEventListener("click", closeDrawer);
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && sidebar.classList.contains("open")) closeDrawer();
    });

    document.querySelectorAll(".nav-item").forEach((btn) => {
      btn.addEventListener("click", () => {
        switchView(btn.dataset.view);
        closeDrawer();
      });
    });
  }

  function switchView(viewId) {
    document.querySelectorAll(".nav-item").forEach((b) => {
      const active = b.dataset.view === viewId;
      b.classList.toggle("active", active);
      b.setAttribute("aria-selected", String(active));
    });
    document.querySelectorAll(".view").forEach((sec) => {
      const active = sec.id === `view-${viewId}`;
      sec.classList.toggle("active", active);
      sec.hidden = !active;
    });
  }

  // ---------- View 1: Prompt Builder ----------

  const builderState = {
    mode: "design",
    style: "editorial",
    format: "natural"
  };

  function initBuilder() {
    const modeGrid = document.getElementById("mode-grid");
    WORKING_MODES.forEach((m) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "choice-card" + (m.id === builderState.mode ? " active" : "");
      btn.dataset.mode = m.id;
      btn.innerHTML = `<strong>${escapeHtml(m.title)}</strong><span>${escapeHtml(m.desc)}</span>`;
      btn.addEventListener("click", () => {
        builderState.mode = m.id;
        modeGrid.querySelectorAll(".choice-card").forEach((c) => c.classList.toggle("active", c.dataset.mode === m.id));
        updatePromptOutput();
      });
      modeGrid.appendChild(btn);
    });

    const typeSel = document.getElementById("project-type-select");
    PROJECT_TYPES.forEach((t) => {
      const opt = document.createElement("option");
      opt.value = t;
      opt.textContent = t;
      typeSel.appendChild(opt);
    });

    const styleWrap = document.getElementById("style-pills");
    STYLE_PRESETS.forEach((s) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "style-pill" + (s.id === builderState.style ? " active" : "");
      btn.dataset.style = s.id;
      btn.textContent = s.label;
      btn.addEventListener("click", () => {
        builderState.style = s.id;
        styleWrap.querySelectorAll(".style-pill").forEach((p) => p.classList.toggle("active", p.dataset.style === s.id));
        updatePromptOutput();
      });
      styleWrap.appendChild(btn);
    });

    const motionSel = document.getElementById("motion-style-select");
    MOTION_STYLES.forEach((ms) => {
      const opt = document.createElement("option");
      opt.value = ms.name;
      opt.textContent = ms.name;
      motionSel.appendChild(opt);
    });

    document.querySelectorAll("[data-prompt-fmt]").forEach((btn) => {
      btn.addEventListener("click", () => {
        builderState.format = btn.dataset.promptFmt;
        document.querySelectorAll("[data-prompt-fmt]").forEach((b) => b.classList.toggle("active", b === btn));
        updatePromptOutput();
      });
    });

    [
      "project-type-select", "audience-input", "goal-input",
      "color-vibe-select", "custom-color-input",
      "motion-style-select", "motion-intensity-select",
      "existing-repo-toggle", "save-profile-toggle"
    ].forEach((id) => {
      const el = document.getElementById(id);
      el.addEventListener("input", updatePromptOutput);
      el.addEventListener("change", updatePromptOutput);
    });

    document.getElementById("surprise-me-btn").addEventListener("click", () => {
      const curated = [
        { type: "Ecommerce store", style: "editorial", color: "Warm and natural", custom: "#0F6B52", motion: "Style 1: Apple-inspired Fluid Motion", intensity: "subtle" },
        { type: "Analytics dashboard", style: "minimal", color: "Light and minimal", custom: "#16324F", motion: "Style 7: Functional Micro-interactions", intensity: "subtle" },
        { type: "Agency website", style: "cinematic", color: "Dark and sophisticated", custom: "#B4532A", motion: "Style 2: Cinematic Scroll Storytelling", intensity: "balanced" },
        { type: "Portfolio", style: "luxury", color: "Luxury and muted", custom: "#6E4B23", motion: "Style 4: Editorial & Kinetic Typography", intensity: "balanced" }
      ];
      const pick = curated[Math.floor(Math.random() * curated.length)];
      document.getElementById("project-type-select").value = pick.type;
      builderState.style = pick.style;
      styleWrap.querySelectorAll(".style-pill").forEach((p) => p.classList.toggle("active", p.dataset.style === pick.style));
      document.getElementById("color-vibe-select").value = "custom";
      document.getElementById("custom-color-input").value = pick.custom;
      document.getElementById("motion-style-select").value = pick.motion;
      document.getElementById("motion-intensity-select").value = pick.intensity;
      updatePromptOutput();
      showToast(`Curated direction applied: ${pick.type} (${pick.style})`);
    });

    const doCopy = () => copyText(document.getElementById("generated-prompt").value, "Prompt copied — paste into your AI editor!");
    document.getElementById("copy-prompt-btn").addEventListener("click", doCopy);
    document.getElementById("copy-prompt-top-btn").addEventListener("click", doCopy);

    document.getElementById("reset-prompt-btn").addEventListener("click", () => {
      document.getElementById("audience-input").value = "";
      document.getElementById("goal-input").value = "";
      document.getElementById("custom-color-input").value = "";
      document.getElementById("color-vibe-select").selectedIndex = 0;
      updatePromptOutput();
      showToast("Prompt builder reset");
    });

    updatePromptOutput();
  }

  function updatePromptOutput() {
    const modeObj = WORKING_MODES.find((m) => m.id === builderState.mode) || WORKING_MODES[0];
    const projectType = document.getElementById("project-type-select").value;
    const audience = document.getElementById("audience-input").value.trim();
    const goal = document.getElementById("goal-input").value.trim();
    const colorVibe = document.getElementById("color-vibe-select").value;
    const customColor = document.getElementById("custom-color-input").value.trim();
    const motion = document.getElementById("motion-style-select").value;
    const intensity = document.getElementById("motion-intensity-select").value;
    const preserve = document.getElementById("existing-repo-toggle").checked;
    const saveProfile = document.getElementById("save-profile-toggle").checked;

    const colorPhrase = (colorVibe === "custom" && customColor)
      ? `starting from ${customColor} (show 3 visual palette previews with WCAG contrast checks)`
      : (customColor ? `${colorVibe} anchored on ${customColor} (show 3 visual palette previews)` : `${colorVibe}`);

    const stylePhrase = builderState.style === "surprise"
      ? "Surprise me with a distinctive domain-authentic direction"
      : `${builderState.style} visual direction`;

    const lines = [];
    if (builderState.format === "command") {
      lines.push(`${modeObj.cmd} ${projectType}${goal ? " — " + goal : ""}`);
    } else {
      const verbMap = {
        design: `Build me a distinctive, production-quality ${projectType.toLowerCase()}`,
        redesign: `Redesign my existing ${projectType.toLowerCase()} so it looks crafted and clear`,
        animate: `Upgrade the animations and micro-interactions in my ${projectType.toLowerCase()}`,
        screenshot: `Use my reference screenshot to design my ${projectType.toLowerCase()} (ask me Scope A/B/C first)`,
        explore: `Show me 3 contrasting visual directions and color previews for my ${projectType.toLowerCase()} before writing code`,
        polish: `Review, critique, and polish my ${projectType.toLowerCase()} across mobile (360px/390px) and desktop (1440px)`
      };
      lines.push(`${verbMap[modeObj.id] || verbMap.design}${goal ? ": " + goal : "."}`);
    }
    if (audience) lines.push(`- Audience: ${audience}`);
    lines.push(`- Visual direction: ${stylePhrase}`);
    lines.push(`- Colors: ${colorPhrase}`);
    lines.push(`- Animation feel: ${motion} at ${intensity} intensity (always respect prefers-reduced-motion)`);
    lines.push(`- Process: Present a concise Design Proposal with visual previews before major changes, verify responsive layouts (360px-1440px), and never invent fake testimonials or stats.`);
    if (preserve) {
      lines.push(`- Safety: Keep Frontend Preservation Mode ON (modify frontend presentation only; 0 backend/API/DB/auth edits) and include the Frontend-Only Verification Report.`);
    }
    if (saveProfile) {
      lines.push(`- Memory: Reuse or save approved choices in .design/profile.json (never overwrite an existing profile without my explicit approval).`);
    }

    document.getElementById("generated-prompt").value = lines.join("\n");
    document.getElementById("routed-summary").innerHTML =
      `<strong>Auto-routed skills:</strong> ${escapeHtml(modeObj.skills)}`;
  }

  // ---------- View 2: Palette & Contrast Studio ----------

  function renderPaletteCards(container, seedHex, includeApplyToProfile) {
    const options = buildCoordinatedPalettes(seedHex);
    container.innerHTML = "";
    options.forEach((opt) => {
      const t = opt.tokens;
      const card = document.createElement("article");
      card.className = "palette-option";
      card.style.background = t["--color-background"];
      card.style.color = t["--color-text-primary"];
      card.style.borderColor = t["--color-border"];

      card.innerHTML = `
        <div>
          <strong style="font-size:0.95rem;">${escapeHtml(opt.title)}</strong>
          <p style="margin:4px 0 0;font-size:0.8rem;color:${t["--color-text-secondary"]}">${escapeHtml(opt.subtitle)}</p>
        </div>
        <div class="mini-ui" style="background:${t["--color-surface"]};border:1px solid ${t["--color-border"]};color:${t["--color-text-primary"]}">
          <span style="justify-self:start;font-size:0.72rem;font-weight:600;padding:2px 8px;border-radius:999px;background:${t["--color-muted"]};border:1px solid ${t["--color-border"]}">${escapeHtml(opt.mode.toUpperCase())} PREVIEW</span>
          <h3>Surface &amp; Hierarchy</h3>
          <p style="color:${t["--color-text-secondary"]}">Readable body copy, crisp 1px borders, and accessible action states.</p>
          <input class="mini-input" type="text" value="Primary ${t["--color-primary"]}" aria-label="Sample input for ${escapeHtml(opt.title)}" style="background:${t["--color-surface"]};color:${t["--color-text-primary"]};border:1px solid ${t["--color-border"]};outline-color:${t["--color-focus"]}" readonly />
          <div class="mini-btn-row">
            <button type="button" class="mini-btn" style="background:${t["--color-primary"]};color:${t["--color-primary-foreground"]};border:none">Primary CTA</button>
            <button type="button" class="mini-btn" style="background:transparent;color:${t["--color-text-primary"]};border:1px solid ${t["--color-border"]}">Secondary</button>
          </div>
        </div>
        <div class="ratio-strip">
          <span class="ratio-badge">Text ${opt.ratios.text}:1</span>
          <span class="ratio-badge">Muted ${opt.ratios.secondary}:1</span>
          <span class="ratio-badge">CTA ${opt.ratios.cta}:1</span>
        </div>
        <div class="action-row">
          <button type="button" class="btn btn-secondary copy-css-btn" style="min-height:36px;font-size:0.82rem;padding:6px 12px">Copy CSS Tokens</button>
          ${includeApplyToProfile ? '<button type="button" class="btn btn-primary use-seed-btn" style="min-height:36px;font-size:0.82rem;padding:6px 12px">Use in Builder</button>' : ""}
        </div>
      `;

      card.querySelector(".copy-css-btn").addEventListener("click", () => {
        copyText(formatCssTokens(opt), `Copied ${opt.title} CSS tokens`);
      });
      const useBtn = card.querySelector(".use-seed-btn");
      if (useBtn) {
        useBtn.addEventListener("click", () => {
          document.getElementById("color-vibe-select").value = "custom";
          document.getElementById("custom-color-input").value = `${opt.title} (${t["--color-primary"]})`;
          document.getElementById("prof-primary").value = t["--color-primary"];
          updatePromptOutput();
          showToast(`Applied ${opt.title} to Prompt Builder & Profile form`);
        });
      }
      container.appendChild(card);
    });
  }

  function initPaletteStudio() {
    const picker = document.getElementById("seed-color-picker");
    const hexInput = document.getElementById("seed-color-hex");
    const grid = document.getElementById("palette-preview-grid");

    const syncSeed = (val) => {
      const rgb = parseHex(val);
      if (!rgb) return;
      const hex = rgbToHex(rgb);
      picker.value = hex;
      hexInput.value = hex;
      renderPaletteCards(grid, hex, true);
    };

    picker.addEventListener("input", () => syncSeed(picker.value));
    hexInput.addEventListener("input", () => {
      if (parseHex(hexInput.value)) syncSeed(hexInput.value);
    });

    document.querySelectorAll(".seed-chip").forEach((chip) => {
      chip.addEventListener("click", () => syncSeed(chip.dataset.seed));
    });

    syncSeed("#0F6B52");

    // Contrast Lab
    const fgPick = document.getElementById("cc-fg-picker");
    const fgHex = document.getElementById("cc-fg-hex");
    const bgPick = document.getElementById("cc-bg-picker");
    const bgHex = document.getElementById("cc-bg-hex");
    const resBox = document.getElementById("cc-result-box");

    const updateContrastLab = () => {
      const fg = parseHex(fgHex.value);
      const bg = parseHex(bgHex.value);
      if (!fg || !bg) {
        resBox.innerHTML = `<span class="muted-text">Enter valid 6-digit #HEX values (e.g. #0F6B52).</span>`;
        return;
      }
      const ratio = contrastRatio(fg, bg);
      const aa = ratio >= 4.5;
      const aaLarge = ratio >= 3.0;
      const aaa = ratio >= 7.0;
      const suggestion = aa ? null : rgbToHex(ensureContrast(fg, bg, 4.5));

      resBox.style.background = rgbToHex(bg);
      resBox.style.color = rgbToHex(fg);
      resBox.innerHTML = `
        <div>
          <div class="contrast-ratio-big">${ratio.toFixed(2)}:1</div>
          <div style="font-size:0.88rem;font-weight:600">Sample body text preview on chosen surface</div>
        </div>
        <div class="ratio-strip">
          <span class="ratio-badge">AA Normal (4.5): ${aa ? "PASS" : "FAIL"}</span>
          <span class="ratio-badge">AA Large/UI (3.0): ${aaLarge ? "PASS" : "FAIL"}</span>
          <span class="ratio-badge">AAA (7.0): ${aaa ? "PASS" : "FAIL"}</span>
          ${suggestion ? `<span class="ratio-badge">Hue-safe fix: ${suggestion}</span>` : ""}
        </div>
      `;
    };

    fgPick.addEventListener("input", () => { fgHex.value = fgPick.value.toUpperCase(); updateContrastLab(); });
    fgHex.addEventListener("input", () => { const r = parseHex(fgHex.value); if (r) { fgPick.value = rgbToHex(r); updateContrastLab(); } });
    bgPick.addEventListener("input", () => { bgHex.value = bgPick.value.toUpperCase(); updateContrastLab(); });
    bgHex.addEventListener("input", () => { const r = parseHex(bgHex.value); if (r) { bgPick.value = rgbToHex(r); updateContrastLab(); } });

    document.getElementById("cc-swap-btn").addEventListener("click", () => {
      const tmp = fgHex.value;
      fgHex.value = bgHex.value;
      bgHex.value = tmp;
      const fr = parseHex(fgHex.value), br = parseHex(bgHex.value);
      if (fr) fgPick.value = rgbToHex(fr);
      if (br) bgPick.value = rgbToHex(br);
      updateContrastLab();
    });

    document.getElementById("cc-autofix-btn").addEventListener("click", () => {
      const fg = parseHex(fgHex.value);
      const bg = parseHex(bgHex.value);
      if (!fg || !bg) return;
      const fixed = rgbToHex(ensureContrast(fg, bg, 4.5));
      fgHex.value = fixed;
      fgPick.value = fixed;
      updateContrastLab();
      showToast(`Adjusted foreground to ${fixed} (>= 4.5:1 AA) while preserving hue`);
    });

    updateContrastLab();
  }

  // ---------- View 3: Offline Screenshot-to-Palette Lab ----------

  function extractCanvasColors(imgOrCanvas) {
    const canvas = document.createElement("canvas");
    const maxDim = 96;
    const w = imgOrCanvas.naturalWidth || imgOrCanvas.width || 160;
    const h = imgOrCanvas.naturalHeight || imgOrCanvas.height || 100;
    const scale = Math.min(1, maxDim / Math.max(w, h));
    canvas.width = Math.max(1, Math.round(w * scale));
    canvas.height = Math.max(1, Math.round(h * scale));
    const ctx = canvas.getContext("2d");
    ctx.drawImage(imgOrCanvas, 0, 0, canvas.width, canvas.height);
    const data = ctx.getImageData(0, 0, canvas.width, canvas.height).data;

    // Quantize into 24-level buckets for fast deterministic local extraction
    const buckets = new Map();
    let total = 0;
    for (let i = 0; i < data.length; i += 4) {
      if (data[i + 3] < 128) continue;
      const qr = Math.round(data[i] / 16) * 16;
      const qg = Math.round(data[i + 1] / 16) * 16;
      const qb = Math.round(data[i + 2] / 16) * 16;
      const key = `${qr},${qg},${qb}`;
      const cur = buckets.get(key) || { r: 0, g: 0, b: 0, n: 0 };
      cur.r += data[i];
      cur.g += data[i + 1];
      cur.b += data[i + 2];
      cur.n += 1;
      buckets.set(key, cur);
      total += 1;
    }

    const sorted = Array.from(buckets.values())
      .map((c) => {
        const rgb = [Math.round(c.r / c.n), Math.round(c.g / c.n), Math.round(c.b / c.n)];
        const [, sat, lig] = rgbToHsl(rgb);
        return { rgb, hex: rgbToHex(rgb), share: total ? c.n / total : 0, sat, lig };
      })
      .sort((a, b) => b.share - a.share);

    // Deduplicate visually similar colors
    const distinct = [];
    for (const item of sorted) {
      const tooClose = distinct.some((d) => {
        const dr = d.rgb[0] - item.rgb[0];
        const dg = d.rgb[1] - item.rgb[1];
        const db = d.rgb[2] - item.rgb[2];
        return Math.sqrt(dr * dr + dg * dg + db * db) < 42;
      });
      if (!tooClose) distinct.push(item);
      if (distinct.length >= 6) break;
    }
    return distinct;
  }

  function initScreenshotLab() {
    const dropzone = document.getElementById("screenshot-dropzone");
    const fileInput = document.getElementById("screenshot-file-input");
    const previewWrap = document.getElementById("screenshot-preview-wrap");
    const previewImg = document.getElementById("screenshot-preview-img");
    const swatchStrip = document.getElementById("extracted-swatches");
    const palettesOut = document.getElementById("screenshot-palettes-out");
    let lastSeedHex = null;
    let lastFileName = "reference.png";

    const renderScreenshotOutput = (swatches) => {
      if (!swatches.length) {
        palettesOut.innerHTML = `<p class="muted-text">Could not read opaque pixels from this image.</p>`;
        return;
      }
      swatchStrip.innerHTML = swatches.map((s) => (
        `<span class="extracted-swatch"><span class="swatch-dot" style="background:${s.hex}"></span>${s.hex} (${(s.share * 100).toFixed(0)}%)</span>`
      )).join("");

      // Prefer the most saturated meaningful cluster as primary seed
      const accentPick = [...swatches].sort((a, b) => (b.sat * (1 - Math.abs(b.lig - 0.45))) - (a.sat * (1 - Math.abs(a.lig - 0.45))))[0];
      lastSeedHex = accentPick.hex;

      const scope = document.querySelector('input[name="screenshot-scope"]:checked').value;
      const scopeText = {
        A: "Option A (extract ONLY the color palette; keep layout, typography, and branding 100% original)",
        B: "Option B (extract colors + broader design language on an original layout)",
        C: "Option C (reconstruct layout structure using my own real copy and brand assets)"
      }[scope];

      const gridWrap = document.createElement("div");
      gridWrap.className = "stack-md";
      const promptBox = document.createElement("div");
      promptBox.className = "code-row";
      const promptText = `/from-screenshot ${lastFileName}\nScope: ${scopeText}\nExtracted swatches: ${swatches.map((s) => s.hex).join(", ")} (primary seed ${lastSeedHex}).\nGenerate >=3 WCAG-checked palettes with visual previews and keep Frontend Preservation Mode ON.`;
      promptBox.innerHTML = `
        <div class="code-row-head">
          <span>Ready Prompt for Your Editor (Scope ${scope})</span>
          <button type="button" class="btn btn-primary" style="min-height:34px;font-size:0.8rem;padding:4px 10px" id="copy-ss-prompt-btn">Copy Prompt</button>
        </div>
        <pre class="code-box">${escapeHtml(promptText)}</pre>
      `;

      const cardsHost = document.createElement("div");
      cardsHost.className = "stack-md";
      renderPaletteCards(cardsHost, lastSeedHex, true);

      palettesOut.innerHTML = "";
      palettesOut.appendChild(promptBox);
      palettesOut.appendChild(cardsHost);

      document.getElementById("copy-ss-prompt-btn").addEventListener("click", () => {
        copyText(promptText, "Copied /from-screenshot prompt!");
      });
    };

    const handleFile = (file) => {
      if (!file || !file.type.startsWith("image/")) {
        showToast("Please select a PNG, JPG, or WEBP image.");
        return;
      }
      lastFileName = file.name;
      const reader = new FileReader();
      reader.onload = () => {
        previewImg.onload = () => {
          previewWrap.hidden = false;
          renderScreenshotOutput(extractCanvasColors(previewImg));
          showToast("Extracted colors locally (zero cloud upload)");
        };
        previewImg.src = reader.result;
      };
      reader.readAsDataURL(file);
    };

    dropzone.addEventListener("click", () => fileInput.click());
    dropzone.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        fileInput.click();
      }
    });
    fileInput.addEventListener("change", () => { if (fileInput.files[0]) handleFile(fileInput.files[0]); });

    ["dragenter", "dragover"].forEach((evt) => {
      dropzone.addEventListener(evt, (e) => { e.preventDefault(); dropzone.classList.add("dragover"); });
    });
    ["dragleave", "drop"].forEach((evt) => {
      dropzone.addEventListener(evt, (e) => { e.preventDefault(); dropzone.classList.remove("dragover"); });
    });
    dropzone.addEventListener("drop", (e) => {
      const f = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0];
      if (f) handleFile(f);
    });

    document.querySelectorAll('input[name="screenshot-scope"]').forEach((r) => {
      r.addEventListener("change", () => {
        if (lastSeedHex && !previewWrap.hidden) renderScreenshotOutput(extractCanvasColors(previewImg));
      });
    });

    document.getElementById("load-demo-screenshot-btn").addEventListener("click", () => {
      const demoCanvas = document.createElement("canvas");
      demoCanvas.width = 320;
      demoCanvas.height = 190;
      const ctx = demoCanvas.getContext("2d");
      ctx.fillStyle = "#F5F2EB";
      ctx.fillRect(0, 0, 320, 190);
      ctx.fillStyle = "#16324F";
      ctx.fillRect(0, 0, 74, 190);
      ctx.fillStyle = "#FFFFFF";
      ctx.fillRect(92, 20, 208, 150);
      ctx.fillStyle = "#B4532A";
      ctx.fillRect(108, 118, 96, 30);
      ctx.fillStyle = "#0F6B52";
      ctx.fillRect(214, 118, 70, 30);
      lastFileName = "sample-reference-ui.png";
      previewImg.onload = () => {
        previewWrap.hidden = false;
        renderScreenshotOutput(extractCanvasColors(previewImg));
        showToast("Analyzed sample UI mockup locally");
      };
      previewImg.src = demoCanvas.toDataURL("image/png");
    });
  }

  // ---------- View 4: Interactive Animation Feel Playground ----------

  function initMotionPlayground() {
    const list = document.getElementById("motion-playground-list");
    const stage = document.getElementById("motion-stage");
    const titleEl = document.getElementById("motion-stage-title");
    const descEl = document.getElementById("motion-stage-desc");
    const chipEl = document.getElementById("stage-engine-chip");
    const drawer = document.getElementById("stage-drawer");
    const simReduced = document.getElementById("simulate-reduced-motion");

    let activeMotion = MOTION_STYLES[0];
    let activeIntensity = "balanced";

    const replay = () => {
      stage.classList.remove("is-animating");
      void stage.offsetWidth;
      stage.classList.add("is-animating");
    };

    const selectStyle = (ms) => {
      activeMotion = ms;
      stage.dataset.style = ms.id;
      titleEl.textContent = ms.name;
      descEl.textContent = ms.short;
      chipEl.textContent = `Engine: ${ms.engine}`;
      list.querySelectorAll(".motion-item").forEach((b) => b.classList.toggle("active", b.dataset.mid === ms.id));
      replay();
    };

    MOTION_STYLES.forEach((ms) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "motion-item" + (ms.id === activeMotion.id ? " active" : "");
      btn.dataset.mid = ms.id;
      btn.innerHTML = `<strong>${escapeHtml(ms.name)}</strong><small>${escapeHtml(ms.short)}</small>`;
      btn.addEventListener("click", () => selectStyle(ms));
      list.appendChild(btn);
    });

    document.getElementById("replay-motion-btn").addEventListener("click", replay);
    document.getElementById("stage-toggle-btn").addEventListener("click", () => {
      const next = drawer.getAttribute("data-open") !== "true";
      drawer.setAttribute("data-open", String(next));
      drawer.setAttribute("aria-hidden", String(!next));
    });

    document.querySelectorAll("#playground-intensity .seg-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        activeIntensity = btn.dataset.int;
        stage.dataset.intensity = activeIntensity;
        document.querySelectorAll("#playground-intensity .seg-btn").forEach((b) => b.classList.toggle("active", b === btn));
        replay();
      });
    });

    simReduced.addEventListener("change", () => {
      stage.classList.toggle("reduced-sim", simReduced.checked);
      replay();
    });

    document.getElementById("apply-motion-to-builder-btn").addEventListener("click", () => {
      document.getElementById("motion-style-select").value = activeMotion.name;
      document.getElementById("motion-intensity-select").value = activeIntensity;
      document.getElementById("prof-anim").value = activeMotion.name.replace(/^Style \d+:\s*/, "").replace(/\s*\(Opt-in\)$/, "");
      document.getElementById("prof-intensity").value = activeIntensity;
      updatePromptOutput();
      switchView("builder");
      showToast(`Applied "${activeMotion.name}" (${activeIntensity}) to Prompt Builder`);
    });

    selectStyle(MOTION_STYLES[0]);
  }

  // ---------- View 5: 13-Editor Hub ----------

  function initEditorHub() {
    const grid = document.getElementById("editor-cards-grid");
    const title = document.getElementById("editor-detail-title");
    const sub = document.getElementById("editor-detail-subtitle");
    const out = document.getElementById("editor-commands-out");
    const targetInput = document.getElementById("editor-target-path");
    const mcpToggle = document.getElementById("editor-mcp-toggle");

    let activeEditor = EDITORS[0];

    const renderCommands = () => {
      const target = targetInput.value.trim() || ".";
      const mcpFlag = mcpToggle.checked ? " --with-mcp" : "";
      title.textContent = activeEditor.name;
      sub.textContent = activeEditor.note;

      const rows = [
        { label: "Python Universal Installer (macOS / Linux / Windows)", cmd: `python tools/install-editor.py --editor ${activeEditor.id} --target "${target}"${mcpFlag}` },
        { label: "Windows PowerShell Wrapper", cmd: `.\\install.ps1 --editor ${activeEditor.id} --target "${target}"${mcpFlag}` },
        { label: "Node.js / npx Zero-Dep CLI", cmd: `npx github:Hamza9238/design-and-animation-skills --editor ${activeEditor.id} --target "${target}"${mcpFlag}` }
      ];

      if (["vscode", "cursor", "windsurf", "antigravity"].includes(activeEditor.id)) {
        rows.push({
          label: "VS Code / OpenVSX Extension (.vsix — No Node Required)",
          cmd: `python extensions/vscode/scripts/build-vsix.py\n${activeEditor.id === "cursor" ? "cursor" : (activeEditor.id === "windsurf" ? "windsurf" : "code")} --install-extension dist/premium-frontend-design-skills-1.3.0.vsix`
        });
      }
      if (activeEditor.id === "claude-code") {
        rows.push({
          label: "Claude Code Native Marketplace Plugin",
          cmd: `/plugin marketplace add Hamza9238/design-and-animation-skills\n/plugin install premium-frontend-design`
        });
      }
      if (activeEditor.id === "antigravity") {
        rows.push({
          label: "Antigravity Global Plugin Install",
          cmd: `python tools/install-editor.py --editor antigravity --scope global`
        });
      }
      if (activeEditor.id === "codex") {
        rows.push({
          label: "Vercel Agent Skills CLI (agentskills.io)",
          cmd: `npx skills add Hamza9238/design-and-animation-skills`
        });
      }

      out.innerHTML = "";
      rows.forEach((r) => {
        const div = document.createElement("div");
        div.className = "code-row";
        div.innerHTML = `
          <div class="code-row-head">
            <span>${escapeHtml(r.label)}</span>
            <button type="button" class="btn btn-secondary" style="min-height:32px;font-size:0.78rem;padding:4px 10px">Copy</button>
          </div>
          <pre class="code-box">${escapeHtml(r.cmd)}</pre>
        `;
        div.querySelector("button").addEventListener("click", () => copyText(r.cmd, `Copied ${r.label}`));
        out.appendChild(div);
      });
    };

    EDITORS.forEach((ed) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "editor-card" + (ed.id === activeEditor.id ? " active" : "");
      btn.dataset.eid = ed.id;
      btn.innerHTML = `<strong>${escapeHtml(ed.name)}</strong><small>${escapeHtml(ed.badge)}</small>`;
      btn.addEventListener("click", () => {
        activeEditor = ed;
        grid.querySelectorAll(".editor-card").forEach((c) => c.classList.toggle("active", c.dataset.eid === ed.id));
        renderCommands();
      });
      grid.appendChild(btn);
    });

    targetInput.addEventListener("input", renderCommands);
    mcpToggle.addEventListener("change", renderCommands);
    renderCommands();
  }

  // ---------- View 6: Workspace Inspector & .design Profile (Live API + Graceful Offline) ----------

  let studioServerOnline = false;
  let pendingProfilePayload = null;

  async function refreshWorkspace() {
    const statusPill = document.getElementById("server-status-pill");
    const statusText = document.getElementById("server-status-text");
    const offlineBanner = document.getElementById("offline-workspace-banner");
    const auditOut = document.getElementById("workspace-audit-out");
    const profStatus = document.getElementById("workspace-profile-status");

    if (window.location.protocol === "file:") {
      studioServerOnline = false;
      offlineBanner.hidden = false;
      auditOut.innerHTML = `<p class="muted-text">Launch <code>python tools/launch-studio.py --path .</code> to scan local project frameworks, protected backend paths, and save <code>.design/profile.json</code> directly.</p>`;
      profStatus.textContent = "Offline mode — use Copy JSON or launch the local Studio server to save directly.";
      return;
    }

    try {
      const [inspectResp, profResp] = await Promise.all([
        fetch("/api/inspect"),
        fetch("/api/profile")
      ]);
      if (!inspectResp.ok) throw new Error("API unavailable");
      const inspect = await inspectResp.json();
      const prof = await profResp.json();

      studioServerOnline = true;
      statusPill.classList.add("connected");
      statusText.textContent = "Connected to Local Project";
      offlineBanner.hidden = true;

      const protectedHtml = (inspect.prohibited_backend_files && inspect.prohibited_backend_files.length)
        ? `<div><strong>Strictly Prohibited Backend Files (${inspect.prohibited_backend_count}) — NEVER Modified:</strong><ul class="protected-list">${inspect.prohibited_backend_files.map((f) => `<li>${escapeHtml(f)}</li>`).join("")}</ul></div>`
        : `<p class="muted-text">No prohibited backend files detected in this folder.</p>`;

      auditOut.innerHTML = `
        <div class="ratio-strip">
          <span class="ratio-badge">Frameworks: ${escapeHtml((inspect.frameworks || []).join(", ") || "None")}</span>
          <span class="ratio-badge">Styling: ${escapeHtml((inspect.styling || []).join(", ") || "None")}</span>
          <span class="ratio-badge">Safe Frontend: ${inspect.safe_frontend_count || 0}</span>
          <span class="ratio-badge">Protected Backend: ${inspect.prohibited_backend_count || 0}</span>
        </div>
        <p class="muted-text">Target: <code>${escapeHtml(inspect.root || ".")}</code></p>
        ${protectedHtml}
      `;

      if (prof.exists && prof.profile) {
        const p = prof.profile;
        profStatus.innerHTML = `Saved profile active: <strong>${escapeHtml(p.projectName || "Project")}</strong> (${escapeHtml(p.visualDirection || "custom")}). Saving again will require explicit overwrite confirmation.`;
        if (p.projectName) document.getElementById("prof-name").value = p.projectName;
        if (p.visualDirection) document.getElementById("prof-direction").value = p.visualDirection;
        if (p.palette && p.palette.tokens && p.palette.tokens["--color-primary"]) {
          document.getElementById("prof-primary").value = p.palette.tokens["--color-primary"];
        }
        if (p.animation && p.animation.intensity) document.getElementById("prof-intensity").value = p.animation.intensity;
      } else {
        profStatus.textContent = "No .design/profile.json saved yet in this project.";
      }
    } catch (_) {
      studioServerOnline = false;
      offlineBanner.hidden = false;
      auditOut.innerHTML = `<p class="muted-text">Local Studio API not detected. Run <code>python tools/launch-studio.py --path .</code> to connect live workspace inspection.</p>`;
      profStatus.textContent = "Offline mode — use Copy JSON below.";
    }
  }

  function initWorkspaceView() {
    const form = document.getElementById("profile-save-form");
    const dialog = document.getElementById("overwrite-dialog");

    const collectPayload = () => ({
      name: document.getElementById("prof-name").value.trim() || "My Project",
      direction: document.getElementById("prof-direction").value,
      primary: document.getElementById("prof-primary").value.trim() || "#0F6B52",
      animation: document.getElementById("prof-anim").value,
      intensity: document.getElementById("prof-intensity").value
    });

    const submitProfile = async (payload, approveOverwrite) => {
      if (!parseHex(payload.primary)) {
        showToast("Enter a valid #HEX color (e.g. #0F6B52)");
        return;
      }
      if (!studioServerOnline) {
        copyText(JSON.stringify(payload, null, 2), "Offline mode: copied profile JSON to clipboard");
        return;
      }
      const resp = await fetch("/api/profile", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(Object.assign({}, payload, { approveOverwrite }))
      });
      const data = await resp.json();
      if (resp.status === 409 && data.requires_approval) {
        pendingProfilePayload = payload;
        if (typeof dialog.showModal === "function") dialog.showModal();
        else if (window.confirm("Replace existing .design/profile.json?")) {
          await submitProfile(payload, true);
        }
        return;
      }
      if (!resp.ok) {
        showToast(data.error || "Could not save profile");
        return;
      }
      showToast("Saved .design/profile.json and synced .design/tokens.css");
      await refreshWorkspace();
    };

    form.addEventListener("submit", (e) => {
      e.preventDefault();
      submitProfile(collectPayload(), false);
    });

    document.getElementById("cancel-overwrite-btn").addEventListener("click", () => {
      pendingProfilePayload = null;
      dialog.close();
      showToast("Kept existing .design/profile.json untouched");
    });

    document.getElementById("confirm-overwrite-btn").addEventListener("click", async () => {
      dialog.close();
      if (pendingProfilePayload) {
        const payload = pendingProfilePayload;
        pendingProfilePayload = null;
        await submitProfile(payload, true);
      }
    });

    document.getElementById("copy-profile-json-btn").addEventListener("click", () => {
      const payload = collectPayload();
      const preview = {
        schemaVersion: "1.0",
        projectName: payload.name,
        visualDirection: payload.direction,
        palette: { name: "Approved Palette", tokens: buildCoordinatedPalettes(payload.primary)[0].tokens },
        animation: { primaryStyle: payload.animation, intensity: payload.intensity, respectReducedMotion: true },
        frontendPreservation: { enabled: true },
        approvedByUser: true
      };
      copyText(JSON.stringify(preview, null, 2), "Copied .design/profile.json");
    });

    document.getElementById("refresh-workspace-btn").addEventListener("click", refreshWorkspace);
    refreshWorkspace();
  }

  // ---------- Boot ----------

  document.addEventListener("DOMContentLoaded", () => {
    initTheme();
    initNavigation();
    initBuilder();
    initPaletteStudio();
    initScreenshotLab();
    initMotionPlayground();
    initEditorHub();
    initWorkspaceView();
  });
})();
