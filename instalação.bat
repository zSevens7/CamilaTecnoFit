@echo off
chcp 65001 >nul
title Instalador do Robo TecnoFit
color 0A

echo =======================================================
echo      🤖 INSTALADOR DO ROBO TECNOFIT - CAMILA
echo =======================================================
echo.

:: VERIFICA SE O PYTHON JÁ EXISTE
python --version >nul 2>&1
if %errorlevel% equ 0 goto TEM_PYTHON

echo [!] Python não encontrado no sistema.
echo [!] Baixando o instalador oficial do Python...
curl -o python_installer.exe https://www.python.org/ftp/python/3.11.8/python-3.11.8-amd64.exe

echo [!] Instalando o Python silenciosamente...
echo [!] Por favor, aguarde. Isso pode levar alguns minutos.
start /wait python_installer.exe /quiet InstallAllUsers=0 PrependPath=1 Include_test=0

echo [V] Python instalado e adicionado ao PATH do Windows com sucesso!
del python_installer.exe

:: Atualiza o PATH na sessão atual sem quebrar o código (agora está fora dos parênteses)
set PATH=%LocalAppData%\Programs\Python\Python311\Scripts\;%LocalAppData%\Programs\Python\Python311\;%PATH%
goto INSTALAR_LIBS

:TEM_PYTHON
echo [V] Python já está instalado no seu computador!

:INSTALAR_LIBS
echo.
echo =======================================================
echo      📦 INSTALANDO AS BIBLIOTECAS NECESSARIAS
echo =======================================================
echo.

python -m pip install --upgrade pip
pip install pyautogui pandas openpyxl customtkinter pyperclip selenium webdriver-manager

echo.
echo =======================================================
echo      ✅ INSTALACAO CONCLUIDA COM SUCESSO!
echo      Voce ja pode fechar esta tela e abrir o
echo      arquivo: Executar.bat
echo =======================================================
pause