@echo off
chcp 65001 >nul
setlocal

set "INPUT_FILE=input/prog.asm"
set "BIN_FILE=output/prog.bin"
set "DUMP_FILE=output/dump.xml"
set "MEM_RANGE=0:20"

set /p "INPUT_FILE=Путь к входному .asm файлу [%INPUT_FILE%]: "
set /p "BIN_FILE=Путь к выходному .bin файлу [%BIN_FILE%]: "
set /p "DUMP_FILE=Путь к файлу дампа .xml [%DUMP_FILE%]: "
set /p "MEM_RANGE=Диапазон памяти (start:end) [%MEM_RANGE%]: "
set /p "TEST_MODE=Тестовый режим ассемблера? (y/n) [n]: "

set "TEST_FLAG="
if /i "%TEST_MODE%"=="y" set "TEST_FLAG=-t"

echo.
echo Сборка:
py src/main.py assemble "%INPUT_FILE%" "%BIN_FILE%" %TEST_FLAG%
if errorlevel 1 (
    echo Ошибка сборки, выполнение остановлено.
    pause
    exit /b 1
)

echo.
echo.
echo.
echo Выполнение:
py src/main.py interpret "%BIN_FILE%" "%DUMP_FILE%" "%MEM_RANGE%"