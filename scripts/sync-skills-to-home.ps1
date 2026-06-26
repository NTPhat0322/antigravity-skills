# PowerShell script to sync antigravity-skills to global user config
$ROOT = Resolve-Path "$PSScriptRoot\.."
$DEST = $env:ANTIGRAVITY_USER_SKILLS_DIR
if (-not $DEST) {
    $DEST = "$env:USERPROFILE\.gemini\config\skills"
}

if (-not (Test-Path $DEST)) {
    New-Item -ItemType Directory -Force -Path $DEST | Out-Null
}

Copy-Item -Path "$ROOT\.agents\skills\*" -Destination $DEST -Recurse -Force
Write-Host "Merged .agents/skills/ from $ROOT into $DEST" -ForegroundColor Green
