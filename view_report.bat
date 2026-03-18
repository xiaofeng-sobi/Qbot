@echo off
chcp 65001 >nul
title AI Video Monitor - 报告查看器

echo ========================================
echo   AI Video Monitor - 报告查看器
echo ========================================
echo.

REM 查找最新报告
if not exist reports\ (
    echo [错误] 报告目录不存在
    pause
    exit /b 1
)

dir /b /od reports\*.md 2>nul | findstr /v "^$" >nul
if %errorlevel% neq 0 (
    echo [错误] 暂无报告文件
    pause
    exit /b 1
)

echo 可用的报告列表:
echo.
set i=0
for %%f in (reports\*.md) do (
    set /a i+=1
    echo !i!. %%~nxf
)
echo.

set /p choice="请选择要查看的报告编号 (1-!i!): "

REM 获取选择的文件
set target=
set i=0
for %%f in (reports\*.md) do (
    set /a i+=1
    if "!i!"=="!choice!" set target=%%f
)

if "%target%"=="" (
    echo 无效的选择
    pause
    exit /b 1
)

echo.
echo 请选择操作:
echo 1. 用默认应用打开
echo 2. 用浏览器打开
echo 3. 用记事本打开
echo 4. 复制文件路径
echo.
set /p action="请输入选项 (1-4): "

if "%action%"=="1" (
    start "" "%target%"
    echo 已打开：%target%
) else if "%action%"=="2" (
    start chrome "%target%" 2>nul || start msedge "%target%" 2>nul || start "%target%"
    echo 已用浏览器打开：%target%
) else if "%action%"=="3" (
    notepad "%target%"
) else if "%action%"=="4" (
    cd "%~dp0%target%" | clip
    echo 文件路径已复制到剪贴板
    echo %cd%\%target%
) else (
    echo 无效选项
)

echo.
pause
