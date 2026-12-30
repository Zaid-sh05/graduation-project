# Lab: running the Whisper experiments on a new PC

Everything lives in `C:\GP-Lab` (outside OneDrive and git). Needs: Windows, Python 3.11, winget, internet. An NVIDIA GPU is optional (see step 5).

1. `mkdir C:\GP-Lab` then copy `install.ps1`, `probe.py`, `bench.py` into it.
2. `powershell -ExecutionPolicy Bypass -File C:\GP-Lab\install.ps1` (about 10 min, log in `C:\GP-Lab\install.log`). Open a NEW terminal afterwards so `ffmpeg` is on PATH.
3. Download the pilot videos (local research copies only, never commit them):
```powershell
cd C:\GP-Lab; mkdir videos, out
$py = ".\.venv\Scripts\python.exe"
& $py -m yt_dlp "https://www.youtube.com/watch?v=mvWZdHi7raw" -f "bv*[height<=720]+ba/b[height<=720]" --merge-output-format mp4 -o "videos/v1.%(ext)s"
& $py -m yt_dlp "https://www.youtube.com/watch?v=9SFtiNMXf9A" -f "bv*[height<=720]+ba/b[height<=720]" --merge-output-format mp4 -o "videos/v2.%(ext)s"
& $py -m yt_dlp "https://www.youtube.com/watch?v=T7SU-9o7HCE" -f "bv*[height<=720]+ba/b[height<=720]" --merge-output-format mp4 -o "videos/v3.%(ext)s"
foreach ($n in 'v1','v2','v3') { ffmpeg -y -i videos\$n.mp4 -t 600 -ar 16000 -ac 1 out\$n.wav }
```
4. `.\.venv\Scripts\python.exe bench.py` (writes `out\*.json` and `out\bench.json`; the first medium run downloads the model).
5. No NVIDIA GPU: in `bench.py` change `device='cuda', compute_type='float16'` to `device='cpu', compute_type='int8'`, expect roughly 5-10x slower, use `small` only.
Earlier results on the RTX 4050 laptop: `bench_results_2026-12-27.json`.
