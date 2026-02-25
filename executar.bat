@echo off
chcp 65001 >nul
title Painel do Robô TecnoFit
color 0B

echo =======================================================
echo      🚀 INICIANDO O ROBO TECNOFIT...
echo =======================================================
echo.
echo [!] Por favor, não feche esta janela preta enquanto
echo     o robô estiver trabalhando!
echo.

:: Inicia o painel
python main.py

:: Se der algum erro e o painel fechar sozinho, o pause segura a tela para você ler o erro.
pause