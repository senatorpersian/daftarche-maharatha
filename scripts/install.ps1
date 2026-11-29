<#
.SYNOPSIS
    Universal Agent Skills Installer for Windows (Daftarche-ye Maharatha)
    Installs one skill, a category, or the entire suite into any AI coding tool.

.EXAMPLE
    .\scripts\install.ps1 -List
    .\scripts\install.ps1 -Target antigravity -Skill "2d-essentials,react-best-practices"
    .\scripts\install.ps1 -Target claude -Category gamedev
    .\scripts\install.ps1 -Target codex -All
#>
[CmdletBinding()]
param(
    [ValidateSet("antigravity", "gemini", "claude", "codex", "cursor", "copilot", "windsurf", "opencode", "workspace")]
    [string]$Target = "antigravity",

    [string]$Skill = "",
    [string]$Category = "",
    [switch]$All,
    [switch]$List,
    [switch]$Force
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
$SkillsSource = Join-Path $RepoRoot "skills"
$CatalogFile = Join-Path $RepoRoot "catalog\skills-index.json"
$CategoriesFile = Join-Path $RepoRoot "catalog\categories.json"

if ($List) {
    $cats = Get-Content -Raw -Encoding UTF8 $CategoriesFile | ConvertFrom-Json
    Write-Host "`n=== Daftarche-ye Maharatha Categories ===" -ForegroundColor Cyan
    foreach ($c in $cats) {
        Write-Host ("{0,-20} {1,4} skills  | {2}" -f $c.id, $c.count, $c.en)
    }
    Write-Host "`nUse -Category <id> or -Skill <name1,name2> or -All" -ForegroundColor Yellow
    exit 0
}

$TargetMap = @{
    "antigravity" = Join-Path $HOME ".gemini\antigravity\skills"
    "gemini"      = Join-Path $HOME ".gemini\skills"
    "claude"      = Join-Path $HOME ".claude\skills"
    "codex"       = Join-Path $HOME ".agents\skills"
    "cursor"      = Join-Path (Get-Location) ".cursor\skills"
    "copilot"     = Join-Path (Get-Location) ".github\skills"
    "windsurf"    = Join-Path $HOME ".codeium\windsurf\skills"
    "opencode"    = Join-Path $HOME ".config\opencode\skills"
    "workspace"   = Join-Path (Get-Location) ".agents\skills"
}

$DestRoot = $TargetMap[$Target]
if (-not (Test-Path $DestRoot)) {
    New-Item -ItemType Directory -Force -Path $DestRoot | Out-Null
}

$Selected = @()
if ($All) {
    $Selected = (Get-ChildItem -Directory $SkillsSource).Name
} elseif ($Category -ne "") {
    $index = Get-Content -Raw -Encoding UTF8 $CatalogFile | ConvertFrom-Json
    $Selected = @($index.skills | Where-Object { $_.category -eq $Category } | ForEach-Object { $_.name })
    if ($Selected.Count -eq 0) {
        throw "No skills found for category '$Category'. Run with -List to inspect categories."
    }
} elseif ($Skill -ne "") {
    $Selected = $Skill.Split(",") | ForEach-Object { $_.Trim() } | Where-Object { $_ -ne "" }
} else {
    throw "Specify -Skill <name>, -Category <id>, -All, or -List."
}

Write-Host "Installing $($Selected.Count) skill(s) -> $DestRoot ($Target)..." -ForegroundColor Cyan
$Installed = 0
foreach ($s in $Selected) {
    $src = Join-Path $SkillsSource $s
    if (-not (Test-Path $src)) {
        Write-Warning "Skill not found: $s (skipped)"
        continue
    }
    $dst = Join-Path $DestRoot $s
    if ((Test-Path $dst) -and (-not $Force)) {
        continue
    }
    Copy-Item -Path $src -Destination $dst -Recurse -Force
    $Installed++
}

Write-Host "Done! Installed/updated $Installed skill(s) in $DestRoot" -ForegroundColor Green
