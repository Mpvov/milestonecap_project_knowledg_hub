# check_final_lock.ps1 - Integrity and ReadOnly lock guard for locked final report files
# ASCII-only: Windows PowerShell 5.1 reads .ps1 without BOM as ANSI.
param(
  [switch]$Approve,
  [switch]$UnlockForEdit,
  [string]$Reason = "",
  [string]$Target = "report/sec2_2_final.md"
)

$root = Split-Path -Parent $PSScriptRoot
$relTarget = $Target.Replace('\', '/')
$targetPath = Join-Path $root ($relTarget.Replace('/', '\'))
$lockPath = Join-Path $root "report\.final.lock.json"

function Load-LockEntries {
  param([string]$Path)
  $list = @()
  if (-not (Test-Path $Path)) {
    return ,$list
  }
  $raw = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
  if ($null -ne $raw.files) {
    foreach ($entry in @($raw.files)) {
      $hist = @()
      if ($null -ne $entry.history) { $hist = @($entry.history) }
      $list += [ordered]@{
        file       = $entry.file
        sha256     = $entry.sha256
        bytes      = $entry.bytes
        lines      = $entry.lines
        updated_at = $entry.updated_at
        reason     = $entry.reason
        history    = $hist
      }
    }
  } elseif ($null -ne $raw.file -and $null -ne $raw.sha256) {
    # Migrate legacy single-file manifest seamlessly
    $hist = @()
    if ($null -ne $raw.history) { $hist = @($raw.history) }
    $list += [ordered]@{
      file       = $raw.file
      sha256     = $raw.sha256
      bytes      = $raw.bytes
      lines      = $raw.lines
      updated_at = $raw.updated_at
      reason     = $raw.reason
      history    = $hist
    }
  }
  return ,$list
}

if ($Approve -and $UnlockForEdit) {
  Write-Host "FAIL cannot combine -Approve and -UnlockForEdit" -ForegroundColor Red
  exit 1
}

if ($UnlockForEdit) {
  if ([string]::IsNullOrWhiteSpace($Reason)) {
    Write-Host 'FAIL -UnlockForEdit requires -Reason "..."' -ForegroundColor Red
    exit 1
  }
  if (-not (Test-Path $targetPath)) {
    Write-Host "FAIL ${relTarget}: file missing" -ForegroundColor Red
    exit 1
  }
  Set-ItemProperty -Path $targetPath -Name IsReadOnly -Value $false
  Write-Host "UNLOCKED ${relTarget} (reason: $Reason). Run -Target ""$relTarget"" -Approve -Reason ""..."" immediately after approved edit." -ForegroundColor Yellow
  exit 0
}

if ($Approve) {
  if ([string]::IsNullOrWhiteSpace($Reason)) {
    Write-Host 'FAIL -Approve requires -Reason "..."' -ForegroundColor Red
    exit 1
  }
  if (-not (Test-Path $targetPath)) {
    Write-Host "FAIL ${relTarget}: file missing" -ForegroundColor Red
    exit 1
  }
  $text = [System.IO.File]::ReadAllText($targetPath, [System.Text.Encoding]::UTF8)
  if ($text.IndexOf([char]0x2014) -ge 0) {
    Write-Host "FAIL ${relTarget}: contains forbidden em-dash (U+2014) -> replace with comma, colon, parentheses, or period" -ForegroundColor Red
    exit 1
  }
  $bytes = (Get-Item $targetPath).Length
  $lines = @($text -split "`r?`n").Count
  $hash = (Get-FileHash -Algorithm SHA256 -Path $targetPath).Hash
  $now = Get-Date -Format "o"

  $entries = Load-LockEntries -Path $lockPath
  $updated = @()
  $found = $false
  $newHistItem = [ordered]@{
    timestamp = $now
    sha256    = $hash
    bytes     = $bytes
    lines     = $lines
    reason    = $Reason
  }
  foreach ($e in $entries) {
    if ($e.file -eq $relTarget) {
      $found = $true
      $hist = @($e.history) + @($newHistItem)
      $updated += [ordered]@{
        file       = $relTarget
        sha256     = $hash
        bytes      = $bytes
        lines      = $lines
        updated_at = $now
        reason     = $Reason
        history    = $hist
      }
    } else {
      $updated += $e
    }
  }
  if (-not $found) {
    $updated += [ordered]@{
      file       = $relTarget
      sha256     = $hash
      bytes      = $bytes
      lines      = $lines
      updated_at = $now
      reason     = $Reason
      history    = @($newHistItem)
    }
  }

  $manifest = [ordered]@{
    files = $updated
  }
  $json = $manifest | ConvertTo-Json -Depth 6
  $utf8NoBom = New-Object System.Text.UTF8Encoding($false)
  [System.IO.File]::WriteAllText($lockPath, $json, $utf8NoBom)

  Set-ItemProperty -Path $targetPath -Name IsReadOnly -Value $true
  Write-Host "OK approved and locked ${relTarget} (SHA256=$hash)"
  exit 0
}

# Default verification mode: check every locked file
if (-not (Test-Path $lockPath)) {
  Write-Host "FAIL report/.final.lock.json: missing lock manifest" -ForegroundColor Red
  exit 1
}

$entries = Load-LockEntries -Path $lockPath
if ($entries.Count -eq 0) {
  Write-Host "FAIL report/.final.lock.json: no locked files declared" -ForegroundColor Red
  exit 1
}

$failed = 0
foreach ($lock in $entries) {
  $fRel = $lock.file
  $fPath = Join-Path $root ($fRel.Replace('/', '\'))
  if (-not (Test-Path $fPath)) {
    Write-Host "FAIL ${fRel}: file missing or renamed -> restore immediately" -ForegroundColor Red
    $failed = 1
    continue
  }
  $currentHash = (Get-FileHash -Algorithm SHA256 -Path $fPath).Hash
  if ($currentHash -ne $lock.sha256) {
    Write-Host "FAIL ${fRel}: UNAUTHORIZED MODIFICATION DETECTED (expected $($lock.sha256), got $currentHash) -> revert immediately (git checkout -- $fRel) or obtain explicit user approval before running scripts/check_final_lock.ps1 -Target ""$fRel"" -Approve -Reason ""...""" -ForegroundColor Red
    $failed = 1
    continue
  }
  $item = Get-Item $fPath
  if (-not $item.IsReadOnly) {
    Write-Host "FAIL ${fRel}: ReadOnly lock missing -> re-lock via approved flow or investigate who unlocked it" -ForegroundColor Red
    $failed = 1
    continue
  }
  Write-Host "OK final report lock ($fRel, SHA256=$($currentHash.Substring(0,12))..., ReadOnly=True)"
}

exit $failed
