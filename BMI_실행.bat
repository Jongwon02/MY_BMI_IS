@echo off
chcp 65001 > nul
REM ===== BMI 계산기 GUI 실행 (더블클릭용) =====
REM 이 배치 파일이 있는 폴더로 이동
cd /d "%~dp0"

REM 실제 파이썬 인터프리터 경로 (Microsoft Store 스텁이 아닌 정식 설치본)
set "PYTHON=%LOCALAPPDATA%\Programs\Python\Python312\python.exe"

if not exist "%PYTHON%" (
    echo [오류] 파이썬을 찾을 수 없습니다: "%PYTHON%"
    echo Python 3.12 설치 경로를 확인해 이 파일의 PYTHON 값을 수정하세요.
    pause
    exit /b 1
)

"%PYTHON%" gui.py

REM 오류로 종료된 경우 메시지를 볼 수 있도록 멈춤
if errorlevel 1 (
    echo.
    echo [프로그램이 오류로 종료되었습니다. 위 메시지를 확인하세요.]
    pause
)
