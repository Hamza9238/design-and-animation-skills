#!/usr/bin/env node
/**
 * Zero-dependency Node CLI installer for Premium Frontend Design & Motion Intelligence.
 * Works via `npx github:Hamza9238/design-and-animation-skills --editor <editor> --target <dir>`.
 */

import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import { fileURLToPath } from "node:url";

const __filename = fileURLToPath(import.meta.url);
const REPO_ROOT = path.resolve(path.dirname(__filename), "..");

const ALL_EDITORS = [
  "vscode", "cursor", "windsurf", "claude-code", "antigravity", "codex",
  "gemini-cli", "cline", "roo-code", "jetbrains", "zed", "opencode", "neovim",
];

function parseArgs(argv) {
  const opts = { editor: "auto", scope: "project", target: ".", force: false, dryRun: false, withMcp: false };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "--editor" || a === "-e") opts.editor = argv[++i] || "auto";
    else if (a === "--scope" || a === "-s") opts.scope = argv[++i] || "project";
    else if (a === "--target" || a === "-t") opts.target = argv[++i] || ".";
    else if (a === "--force") opts.force = true;
    else if (a === "--dry-run") opts.dryRun = true;
    else if (a === "--with-mcp") opts.withMcp = true;
    else if (a === "--help" || a === "-h") {
      console.log(`Usage: npx github:Hamza9238/design-and-animation-skills [options]

Options:
  --editor <name>   auto | all | ${ALL_EDITORS.join(" | ")}
  --scope <scope>   project (default) | global
  --target <dir>    Target project directory (default: .)
  --with-mcp        Generate MCP server config pointing to mcp/server.py
  --force           Overwrite existing AGENTS.md or editor rule files
  --dry-run         Preview actions without writing files`);
      process.exit(0);
    }
  }
  return opts;
}

function copyTree(src, dst, dryRun, actions) {
  if (!fs.existsSync(src)) return;
  actions.push(`copy ${dst}`);
  if (dryRun) return;
  fs.mkdirSync(dst, { recursive: true });
  for (const entry of fs.readdirSync(src, { withFileTypes: true })) {
    const s = path.join(src, entry.name);
    const d = path.join(dst, entry.name);
    if (entry.isDirectory()) copyTree(s, d, dryRun, actions);
    else fs.copyFileSync(s, d);
  }
}

function copyFileSafe(src, dst, force, dryRun, actions, skipped) {
  if (!fs.existsSync(src)) return;
  if (fs.existsSync(dst) && !force) {
    skipped.push(dst);
    return;
  }
  actions.push(`write ${dst}`);
  if (dryRun) return;
  fs.mkdirSync(path.dirname(dst), { recursive: true });
  fs.copyFileSync(src, dst);
}

function writeMcpJson(dst, topKey, force, dryRun, actions, skipped) {
  if (fs.existsSync(dst) && !force) {
    skipped.push(dst);
    return;
  }
  const serverPath = path.join(REPO_ROOT, "mcp", "server.py").replace(/\\/g, "/");
  const payload = { [topKey]: { "premium-frontend-design-tools": { command: "python", args: [serverPath] } } };
  actions.push(`write ${dst}`);
  if (dryRun) return;
  fs.mkdirSync(path.dirname(dst), { recursive: true });
  fs.writeFileSync(dst, JSON.stringify(payload, null, 2) + "\n", "utf8");
}

function detectEditors(target) {
  const markers = [
    [".claude", "claude-code"], [".cursor", "cursor"], [".windsurf", "windsurf"],
    [".vscode", "vscode"], [".github", "vscode"], [".agents", "codex"],
    [".gemini", "gemini-cli"], [".clinerules", "cline"], [".roo", "roo-code"],
    [".idea", "jetbrains"], [".junie", "jetbrains"], [".zed", "zed"],
  ];
  const found = [];
  for (const [folder, ed] of markers) {
    if (fs.existsSync(path.join(target, folder)) && !found.includes(ed)) found.push(ed);
  }
  return found.length > 0 ? found : ["vscode", "codex"];
}

function main() {
  const opts = parseArgs(process.argv.slice(2));
  const target = path.resolve(opts.target);
  const home = os.homedir();
  const skillsSrc = path.join(REPO_ROOT, "skills");
  const commandsSrc = path.join(REPO_ROOT, "commands");
  const editorsSrc = path.join(REPO_ROOT, "editors");

  const editors = opts.editor === "all"
    ? ALL_EDITORS
    : opts.editor === "auto"
      ? (opts.scope === "project" ? detectEditors(target) : ["claude-code", "cursor", "codex"])
      : [opts.editor];

  const actions = [];
  const skipped = [];

  for (const ed of editors) {
    if (opts.scope === "global") {
      if (ed === "antigravity") {
        const dst = path.join(home, ".gemini", "config", "plugins", "premium-frontend-design");
        copyFileSafe(path.join(REPO_ROOT, "plugin.json"), path.join(dst, "plugin.json"), true, opts.dryRun, actions, skipped);
        copyFileSafe(path.join(REPO_ROOT, "assets", "logo.svg"), path.join(dst, "assets", "logo.svg"), true, opts.dryRun, actions, skipped);
        copyFileSafe(path.join(REPO_ROOT, "rules", "AGENTS.md"), path.join(dst, "rules", "AGENTS.md"), true, opts.dryRun, actions, skipped);
        copyTree(skillsSrc, path.join(dst, "skills"), opts.dryRun, actions);
      } else if (ed === "claude-code") {
        copyTree(skillsSrc, path.join(home, ".claude", "skills"), opts.dryRun, actions);
        copyTree(commandsSrc, path.join(home, ".claude", "commands"), opts.dryRun, actions);
      } else if (ed === "cursor") {
        copyTree(skillsSrc, path.join(home, ".cursor", "skills"), opts.dryRun, actions);
      } else if (ed === "windsurf") {
        copyTree(skillsSrc, path.join(home, ".codeium", "windsurf", "skills"), opts.dryRun, actions);
      } else if (ed === "gemini-cli") {
        copyTree(skillsSrc, path.join(home, ".gemini", "skills"), opts.dryRun, actions);
      } else {
        copyTree(skillsSrc, path.join(home, ".agents", "skills"), opts.dryRun, actions);
      }
      continue;
    }

    if (ed === "vscode") {
      copyTree(skillsSrc, path.join(target, ".github", "skills"), opts.dryRun, actions);
      copyFileSafe(path.join(editorsSrc, "vscode-copilot", "copilot-instructions.md"), path.join(target, ".github", "copilot-instructions.md"), opts.force, opts.dryRun, actions, skipped);
      if (opts.withMcp) writeMcpJson(path.join(target, ".vscode", "mcp.json"), "servers", opts.force, opts.dryRun, actions, skipped);
    } else if (ed === "cursor") {
      copyTree(skillsSrc, path.join(target, ".cursor", "skills"), opts.dryRun, actions);
      copyTree(path.join(editorsSrc, "cursor", "rules"), path.join(target, ".cursor", "rules"), opts.dryRun, actions);
      copyTree(commandsSrc, path.join(target, ".cursor", "commands"), opts.dryRun, actions);
      if (opts.withMcp) writeMcpJson(path.join(target, ".cursor", "mcp.json"), "mcpServers", opts.force, opts.dryRun, actions, skipped);
    } else if (ed === "windsurf") {
      copyTree(skillsSrc, path.join(target, ".windsurf", "skills"), opts.dryRun, actions);
      copyTree(path.join(editorsSrc, "windsurf", "rules"), path.join(target, ".windsurf", "rules"), opts.dryRun, actions);
    } else if (ed === "claude-code") {
      copyTree(skillsSrc, path.join(target, ".claude", "skills"), opts.dryRun, actions);
      copyTree(commandsSrc, path.join(target, ".claude", "commands"), opts.dryRun, actions);
      if (opts.withMcp) writeMcpJson(path.join(target, ".mcp.json"), "mcpServers", opts.force, opts.dryRun, actions, skipped);
    } else if (ed === "antigravity") {
      const dst = path.join(target, ".agents", "plugins", "premium-frontend-design");
      copyFileSafe(path.join(REPO_ROOT, "plugin.json"), path.join(dst, "plugin.json"), true, opts.dryRun, actions, skipped);
      copyFileSafe(path.join(REPO_ROOT, "assets", "logo.svg"), path.join(dst, "assets", "logo.svg"), true, opts.dryRun, actions, skipped);
      copyFileSafe(path.join(REPO_ROOT, "rules", "AGENTS.md"), path.join(dst, "rules", "AGENTS.md"), true, opts.dryRun, actions, skipped);
      copyTree(skillsSrc, path.join(dst, "skills"), opts.dryRun, actions);
    } else if (ed === "codex") {
      copyTree(skillsSrc, path.join(target, ".agents", "skills"), opts.dryRun, actions);
      copyFileSafe(path.join(REPO_ROOT, "AGENTS.md"), path.join(target, "AGENTS.md"), opts.force, opts.dryRun, actions, skipped);
    } else if (ed === "gemini-cli") {
      copyTree(skillsSrc, path.join(target, ".gemini", "skills"), opts.dryRun, actions);
      copyFileSafe(path.join(REPO_ROOT, "GEMINI.md"), path.join(target, "GEMINI.md"), opts.force, opts.dryRun, actions, skipped);
    } else if (ed === "cline") {
      copyTree(path.join(editorsSrc, "cline"), path.join(target, ".clinerules"), opts.dryRun, actions);
      copyTree(skillsSrc, path.join(target, ".agents", "skills"), opts.dryRun, actions);
    } else if (ed === "roo-code") {
      copyTree(path.join(editorsSrc, "roo-code"), path.join(target, ".roo", "rules"), opts.dryRun, actions);
      copyTree(skillsSrc, path.join(target, ".agents", "skills"), opts.dryRun, actions);
    } else if (ed === "jetbrains") {
      copyFileSafe(path.join(editorsSrc, "jetbrains", "junie-guidelines.md"), path.join(target, ".junie", "guidelines.md"), opts.force, opts.dryRun, actions, skipped);
      copyFileSafe(path.join(editorsSrc, "jetbrains", "ai-assistant-rule.md"), path.join(target, ".aiassistant", "rules", "frontend-design.md"), opts.force, opts.dryRun, actions, skipped);
      copyTree(skillsSrc, path.join(target, ".agents", "skills"), opts.dryRun, actions);
      copyFileSafe(path.join(REPO_ROOT, "AGENTS.md"), path.join(target, "AGENTS.md"), opts.force, opts.dryRun, actions, skipped);
    } else if (ed === "zed") {
      copyFileSafe(path.join(REPO_ROOT, "AGENTS.md"), path.join(target, "AGENTS.md"), opts.force, opts.dryRun, actions, skipped);
      copyFileSafe(path.join(editorsSrc, "zed", "rules.md"), path.join(target, ".rules"), opts.force, opts.dryRun, actions, skipped);
      copyTree(skillsSrc, path.join(target, ".agents", "skills"), opts.dryRun, actions);
    } else if (ed === "opencode") {
      copyTree(skillsSrc, path.join(target, ".agents", "skills"), opts.dryRun, actions);
      copyFileSafe(path.join(REPO_ROOT, "AGENTS.md"), path.join(target, "AGENTS.md"), opts.force, opts.dryRun, actions, skipped);
      copyFileSafe(path.join(editorsSrc, "opencode", "opencode.jsonc"), path.join(target, "opencode.jsonc"), opts.force, opts.dryRun, actions, skipped);
    } else if (ed === "neovim") {
      copyTree(skillsSrc, path.join(target, ".agents", "skills"), opts.dryRun, actions);
      copyFileSafe(path.join(editorsSrc, "neovim", "avante-codecompanion.lua"), path.join(target, ".nvim-design-skills.lua"), opts.force, opts.dryRun, actions, skipped);
    }
  }

  console.log(`${opts.dryRun ? "[DRY RUN] " : ""}Installed Premium Frontend Design Skills (${opts.scope}) for: ${editors.join(", ")}`);
  for (const a of actions) console.log(`  + ${a}`);
  if (skipped.length) {
    console.log("Skipped existing files (pass --force to overwrite):");
    for (const s of skipped) console.log(`  - ${s}`);
  }
}

main();
