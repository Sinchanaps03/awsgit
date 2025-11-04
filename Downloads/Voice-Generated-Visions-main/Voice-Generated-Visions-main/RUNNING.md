# Run locally (recommended)

Follow these steps to run the app on your machine (Windows PowerShell examples):

1. Create and activate a Python 3.10+ virtual environment (this repo tested with 3.10):
```powershell
cd "C:\Users\Sinchana P S\Downloads\Voice-Generated-Visions-main\Voice-Generated-Visions-main"
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

2. Provide API credentials (either environment variables or an `API.yml`):

Environment variables (PowerShell):
```powershell
$env:ASSEMBLYAI_API_KEY = "your_real_assemblyai_key"
$env:TOGETHER_API_KEY = "your_real_together_key"
python app.py
```

Or create `API.yml` next to `app.py` (do not commit real keys to public repos):
```yaml
assemblyai: "YOUR_ASSEMBLYAI_API_KEY"
Together_api: "YOUR_TOGETHER_API_KEY"
```

3. Run the app:
```powershell
python app.py
```

Gradio will print a local URL (http://127.0.0.1:7860) and may also provide a temporary public share URL.

Notes:
- Keep the terminal open while the server runs.
- This repository includes `API.example.yml` as a template. Copy it to `API.yml` and fill your keys.
- The `.venv` folder and `API.yml` are ignored via `.gitignore` to avoid leaking keys and virtual env files.
