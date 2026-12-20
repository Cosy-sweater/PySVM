@echo off
chcp 65001 >nul
setlocal

set "INPUT_FILE=input/prog.asm"
set "OUTPUT_PATH=output/"

set /p "INPUT_FILE=Путь к входному файлу: "
set /p "OUTPUT_PATH=Путь к выходному файлу: "
set /p "TEST_MODE=Тестовый режим? (y/n) [n]: "

set "TEST_FLAG="
if /i "%TEST_MODE%"=="y" set "TEST_FLAG=-t"


py src/main.py "%INPUT_FILE%" "%OUTPUT_PATH%" %TEST_FLAG%

