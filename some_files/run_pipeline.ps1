# ======================================
# RUN UNIFIED PRODUCER + PATHWAY
# ======================================

$projectPath = $PSScriptRoot

Write-Host "Activating virtual environment..."
& "$projectPath\.venv\Scripts\Activate.ps1"

# -------- PATHWAY WINDOW --------
Start-Process powershell -ArgumentList @(
    "-NoExit",
    "-Command",
    "cd '$projectPath'; .\.venv\Scripts\Activate.ps1; python './pathway_app/pathway_sentiment.py'"
)

Start-Sleep -Seconds 2

# -------- UNIFIED PRODUCER --------
Start-Process powershell -ArgumentList @(
    "-NoExit",
    "-Command",
    "cd '$projectPath'; .\.venv\Scripts\Activate.ps1; python './producer/unified_producer.py' tesla"
)

Write-Host "`Streaming pipeline started."
Write-Host "Output data/pathway_output.jsonl"
