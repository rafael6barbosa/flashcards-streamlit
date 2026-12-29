@echo off
title Flashcards for Developers
echo ============================================
echo         Flashcards for Developers
echo ============================================
echo.
echo Iniciando o aplicativo...
echo O navegador integrado sera aberto automaticamente.
echo Para encerrar o app, feche esta janela.
echo.

REM Caminho absoluto baseado na localização do .bat
set BASEDIR=%~dp0

call "%BASEDIR%venv\Scripts\activate.bat"

start "" /b python -m streamlit run "%BASEDIR%src\app.py" --server.address 0.0.0.0 --server.port 8501 --server.headless true

REM Aguarda a aplicacao ficar pronta antes de abrir o navegador integrado.
timeout /t 3 /nobreak >nul

start "" "vscode://simpleBrowser.open?url=http://127.0.0.1:8501"

pause
