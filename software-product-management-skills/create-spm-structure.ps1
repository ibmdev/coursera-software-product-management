param(
    [string]$Root = 'C:\developpement\coursera\bootcamp-coursera\software-product-management-skills'
)
$ErrorActionPreference = 'Stop'
$skills = @(
    'spm-product-vision', 'spm-success-criteria',
    'spm-process-definition', 'spm-requirements-review',
    'spm-risk-management', 'spm-verification',
    'spm-validation', 'spm-monitoring'
)
$directories = @(
    'knowledge/C1-introduction', 'knowledge/C2-software-process',
    'knowledge/C3-requirements', 'knowledge/C4-agile-planning',
    'knowledge/C5-reviews-and-metrics', 'knowledge/C6-capstone',
    'workflows', 'compatibility', 'examples', 'evaluations'
)
$files = @(
    'README.md', 'CHANGELOG.md', 'CLAUDE.md', '.gitignore',
    'workflows/new-product.md', 'workflows/new-feature.md',
    'workflows/existing-project.md', 'compatibility/matt-pocock.md'
)
foreach ($skill in $skills) {
    $directories += @("skills/$skill", "skills/$skill/references", "skills/$skill/templates")
    $files += "skills/$skill/SKILL.md"
}
New-Item -ItemType Directory -Path $Root -Force | Out-Null
foreach ($directory in $directories) {
    New-Item -ItemType Directory -Path (Join-Path $Root $directory) -Force | Out-Null
}
foreach ($file in $files) {
    $path = Join-Path $Root $file
    if (-not (Test-Path -LiteralPath $path)) {
        New-Item -ItemType File -Path $path | Out-Null
    }
}
Write-Host 'Arborescence creee avec succes.' -ForegroundColor Green
tree.com $Root /F /A
