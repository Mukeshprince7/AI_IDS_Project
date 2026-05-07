@echo off

title AI Intrusion Detection System

cd /d %~dp0

call venv\Scripts\activate

start "AI Detection Engine" cmd /k python detection_engine/live_detection.py

timeout /t 2 >nul

start http://localhost:8501

streamlit run dashboard/app.py