# Twitter Chrome Profile Launcher
param(
    [string]$Url = "https://x.com",
    [int]$ProfileCount = 10
)

# Chrome executable path
$ChromePath = "C:\Program Files\Google\Chrome\Application\chrome.exe"

# Alternative Chrome paths
$AlternativePaths = @(
    "C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    "$env:USERPROFILE\AppData\Local\Google\Chrome\Application\chrome.exe"
)

# Find Chrome executable
if (-not (Test-Path $ChromePath)) {
    foreach ($AltPath in $AlternativePaths) {
        if (Test-Path $AltPath) {
            $ChromePath = $AltPath
            break
        }
    }
}

if (-not (Test-Path $ChromePath)) {
    Write-Error "Chrome executable not found. Please install Chrome or update the script path."
    exit 1
}

Write-Host "🚀 Launching $ProfileCount Chrome profiles..." -ForegroundColor Green
Write-Host "📍 Target URL: $Url" -ForegroundColor Cyan
Write-Host "=" * 50

# Launch profiles in parallel
$Jobs = @()
for ($i = 1; $i -le $ProfileCount; $i++) {
    $ProfileName = "TwitterAccount$i"
    $ProfileDir = "$env:USERPROFILE\ChromeProfiles\$ProfileName"
    
    $Job = Start-Job -ScriptBlock {
        param($ChromePath, $ProfileDir, $Url, $ProfileName)
        
        $Arguments = @(
            "--user-data-dir=`"$ProfileDir`"",
            "--profile-directory=Default",
            "$Url",
            "--new-window"
        )
        
        try {
            Start-Process -FilePath $ChromePath -ArgumentList $Arguments -WindowStyle Normal
            return "✅ Launched Chrome profile: $ProfileName"
        } catch {
            return "❌ Failed to launch profile ${ProfileName}: $($_.Exception.Message)"
        }
    } -ArgumentList $ChromePath, $ProfileDir, $Url, $ProfileName
    
    $Jobs += $Job
}

# Wait for all jobs to complete and show results
$Jobs | ForEach-Object {
    $Result = Receive-Job -Job $_ -Wait
    Write-Host $Result
    Remove-Job -Job $_
}

Write-Host "=" * 50
Write-Host "✨ All profiles launched!" -ForegroundColor Green
Write-Host "💡 Tip: You may need to log in to each account on first use" -ForegroundColor Yellow 