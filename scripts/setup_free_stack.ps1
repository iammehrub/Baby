param(
    [switch]$InstallMithi
)

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

if (-not (Get-Command node -ErrorAction SilentlyContinue)) {
    throw "Node.js 20+ is required. Install the current Node.js LTS, then rerun this script."
}
$version = (& node --version).Trim()
$nodeMajor = 0
try { $nodeMajor = [int](($version.TrimStart("v").Split("."))[0]) } catch { $nodeMajor = 0 }
if ($nodeMajor -lt 20) {
    throw "Detected Node.js $version. OpenBone requires Node.js 20 or newer."
}

Write-Host "Installing Baby's OpenBone packages..."
npm install --no-audit --no-fund
if ($LASTEXITCODE -ne 0) { throw "npm install failed." }

Write-Host "Generating the reusable Baby Hero rig..."
npm run character:build
if ($LASTEXITCODE -ne 0) { throw "OpenBone rig generation failed." }

Write-Host "Validating the generated character project..."
npm run character:validate
if ($LASTEXITCODE -ne 0) { throw "OpenBone validation failed." }

Write-Host "OpenBone setup complete."
Write-Host "To render a rig frame, run: npm run character:render"
Write-Host "To connect the OpenBone MCP server, use the repository's .mcp.json."

if ($InstallMithi) {
    if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
        throw "Python 3.10+ is required for Mithi. Install Python and rerun with -InstallMithi."
    }
    $pythonVersion = & python -c "import sys; print('%d.%d' % sys.version_info[:2])"
    $parts = $pythonVersion.Split(".")
    if ([int]$parts[0] -lt 3 -or ([int]$parts[0] -eq 3 -and [int]$parts[1] -lt 10)) {
        throw "Python 3.10+ is required for Mithi; found $pythonVersion."
    }

    Write-Host "Creating an isolated Mithi environment. PyTorch and speech dependencies require several GB of downloads."
    python -m venv .venv_mithi
    if ($LASTEXITCODE -ne 0) { throw "Could not create the Mithi virtual environment." }

    $Vpy = Join-Path $Root ".venv_mithi\Scripts\python.exe"
    & $Vpy -m pip install --upgrade pip
    if ($LASTEXITCODE -ne 0) { throw "pip upgrade failed." }
    & $Vpy -m pip install -r requirements-tts-mithi.txt
    if ($LASTEXITCODE -ne 0) { throw "Mithi dependencies failed to install." }
    & $Vpy -m spacy download en_core_web_sm
    if ($LASTEXITCODE -ne 0) { throw "spaCy language package installation failed." }

    New-Item -ItemType Directory -Force -Path "models" | Out-Null
    $Hf = Join-Path $Root ".venv_mithi\Scripts\hf.exe"
    & $Hf download Oomni/mithi-v2-flash --local-dir models/mithi-v2-flash
    if ($LASTEXITCODE -ne 0) { throw "Mithi model download failed." }
    Write-Host "Mithi model setup completed. Use .venv_mithi\Scripts\python.exe for TTS."
}

Write-Host "No paid API key was added. LTX/Wan weights and ComfyUI GPU setup remain separate optional installs."
