@echo off
chcp 65001 >nul
title AI Video Monitor - 行业监控

echo ========================================
echo   AI Video Monitor - 行业监控启动器
echo ========================================
echo.

REM 检查 Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [错误] 请先安装 Python
    pause
    exit /b 1
)

echo 请选择运行模式:
echo.
echo 1. 单次执行（测试用）
echo 2. 定时任务模式（持续运行）
echo 3. 查看今日报告
echo 4. 退出
echo.
set /p choice="请输入选项 (1-4): "

if "%choice%"=="1" (
    echo.
    echo 正在执行单次任务...
    python main.py --once
    echo.
    pause
) else if "%choice%"=="2" (
    echo.
    echo 正在启动定时任务...
    python main.py
) else if "%choice%"=="3" (
    if exist reports\ (
        dir /b /od reports\*.md | findstr /v "^$" >nul
        if %errorlevel% equ 0 (
            for %%f in ('dir /b /od reports\*.md') do set latest=%%f
            echo.
            echo 打开最新报告：%latest%
            notepad reports\%latest%
        ) else (
            echo 暂无报告
        )
    ) else (
        echo 报告目录不存在
    )
    pause
) else if "%choice%"=="4" (
    exit /b
) else (
    echo 无效选项
    pause
)
