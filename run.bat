@echo off
set PYTHONUTF8=1
echo Installing dependencies...
pip install -r requirements.txt -q
echo Starting EB-1A Scorer on http://localhost:5050
echo.
start http://localhost:5050
python app.py
