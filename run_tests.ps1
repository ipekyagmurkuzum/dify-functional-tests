# Run all functional tests for the Dify platform
# Usage: .\run_tests.ps1 [-smoke] [-mark <marker>] [-headed]

param(
    [switch]$smoke,
    [string]$mark = "",
    [switch]$headed
)

$headedFlag = if ($headed) { "--headed" } else { "" }

if ($smoke) {
    Write-Host "Running smoke tests..."
    pytest -m smoke $headedFlag
} elseif ($mark) {
    Write-Host "Running tests marked: $mark"
    pytest -m $mark $headedFlag
} else {
    Write-Host "Running all tests..."
    pytest $headedFlag
}
