$ErrorActionPreference='Continue'
New-Item -ItemType Directory -Force C:\GP-Lab | Out-Null
Set-Location C:\GP-Lab
$log='C:\GP-Lab\install.log'; function L($m){ "$(Get-Date -f HH:mm:ss) $m" | Tee-Object -FilePath $log -Append }
L 'start'
if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) { L 'winget ffmpeg'; winget install --id Gyan.FFmpeg -e --accept-source-agreements --accept-package-agreements --silent 2>&1 | Out-String | % { L $_ } }
$py = $null
try { $py = (& py -3.11 -c "import sys;print(sys.executable)") } catch {}
if (-not $py) { $py = (Get-Command python -ErrorAction Stop).Source; L "py launcher for 3.11 not found, using $py" }
if (-not (Test-Path 'C:\GP-Lab\.venv')) { L 'venv'; & $py -m venv C:\GP-Lab\.venv }
$pip='C:\GP-Lab\.venv\Scripts\python.exe'
& $pip -m pip install -q --upgrade pip 2>&1 | Out-Null
L 'pip core'; & $pip -m pip install -q faster-whisper jiwer "scenedetect[opencv]" yt-dlp arabic-reshaper python-bidi pyyaml pandas matplotlib 2>&1 | Select -Last 3 | % { L $_ }
L 'pip cuda libs'; & $pip -m pip install -q nvidia-cublas-cu12 "nvidia-cudnn-cu12==9.*" 2>&1 | Select -Last 3 | % { L $_ }
L 'pip torch cpu + easyocr'; & $pip -m pip install -q torch torchvision --index-url https://download.pytorch.org/whl/cpu 2>&1 | Select -Last 3 | % { L $_ }
& $pip -m pip install -q easyocr 2>&1 | Select -Last 3 | % { L $_ }
L 'done'
