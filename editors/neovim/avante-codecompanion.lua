-- Neovim integration for Premium Frontend Design & Motion Intelligence
-- Works with avante.nvim, codecompanion.nvim, and mcphub.nvim (MCP).
-- Replace `DESIGN_SKILLS_DIR` with the absolute path where you cloned this repo.

local DESIGN_SKILLS_DIR = vim.fn.expand("~/design-and-animation-skills")

return {
  -- Example 1: codecompanion.nvim + mcphub.nvim / custom prompt library
  codecompanion = {
    prompt_library = {
      ["Frontend Design Orchestrator"] = {
        strategy = "chat",
        description = "Launch the Premium Frontend Design & Motion Intelligence orchestrator",
        prompts = {
          {
            role = "system",
            content = function()
              local path = DESIGN_SKILLS_DIR .. "/skills/frontend-design-orchestrator/SKILL.md"
              local lines = vim.fn.filereadable(path) == 1 and vim.fn.readfile(path) or {}
              return table.concat(lines, "\n")
            end,
          },
        },
      },
    },
  },

  -- Example 2: avante.nvim / mcphub.nvim MCP server configuration
  mcp_servers = {
    ["premium-frontend-design-tools"] = {
      command = "python",
      args = { DESIGN_SKILLS_DIR .. "/mcp/server.py" },
    },
  },
}
