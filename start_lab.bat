@echo off
chcp 65001 > nul
set PYTHONIOENCODING=utf-8
color 0A
cd /d "%~dp0"

echo ===================================================
echo [LAB] BEM VINDO AO LABORATORIO EDUCAMOB
echo ===================================================

if not exist "services\mobme-api\.env.lab" (
    echo [*] Ativando Guardrail de Laboratorio
    echo ENVIRONMENT=lab> "services\mobme-api\.env.lab"
)

echo.
echo Iniciando Back-end (IA e WhatsApp)...
start "Laboratorio - Mob.me IA" /d "%~dp0services\mobme-api" cmd /k "uvicorn main:app --reload --port 8000"

echo Iniciando Front-end (Next.js)...
start "Laboratorio - Mob.me Front" /d "%~dp0apps\mobme-source" cmd /k "npm run dev"

echo Iniciando Ngrok (Tunel de WhatsApp)...
start "Laboratorio - Ngrok Tunnel" /d "%~dp0" cmd /k "ngrok http 8000"

echo.
echo ===================================================
echo [LAB] Laboratorio montado com sucesso!
echo - IA disponivel em: http://localhost:8000
echo - Chat Front-end em: http://localhost:3000
echo ===================================================
echo.
pause
