<#
.SYNOPSIS
  Universal Windows PowerShell installer for Premium Frontend Design & Motion Intelligence.
.EXAMPLE
  .\install.ps1 --editor cursor --target C:\path\to\project --with-mcp
  .\install.ps1 --editor all --target C:\path\to\project
#>

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

if (Get-Command python -ErrorAction SilentlyContinue) {
  & python "$ScriptDir\tools\install-editor.py" @args
  exit $LASTEXITCODE
} elseif (Get-Command node -ErrorAction SilentlyContinue) {
  & node "$ScriptDir\bin\install.mjs" @args
  exit $LASTEXITCODE
} else {
  Write-Error "Python 3 or Node.js is required to run the installer."
  exit 1
}
