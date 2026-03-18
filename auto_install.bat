@echo off
chcp 65001 >nul
title AI Video Monitor - 全自动安装配置工具

color 0A
echo.
echo ========================================
echo   AI Video Monitor - 全自动安装工具
echo ========================================
echo.
echo 本工具将自动完成以下操作:
echo  1. 检查并安装 Python
echo  2. 配置 IntelliJ IDEA Python 插件
echo  3. 安装项目依赖
echo  4. 创建桌面快捷方式
echo.
echo 按任意键开始...
pause >nul

REM ================================
REM 步骤 1: 检查 Python
REM ================================
echo.
echo [步骤 1/4] 检查 Python 安装状态...
python --version >nul 2>&1
if %errorlevel% equ 0 (
    echo [✓] Python 已安装
    python --version
) else (
    echo [!] Python 未安装，正在打开下载页面...
    echo.
    echo 请按照以下步骤手动安装:
    echo  1. 在打开的网页下载 Python 安装包
    echo  2. 运行安装包
    echo  3. 【重要】勾选 "Add Python to PATH"
    echo  4. 点击 "Install Now"
    echo  5. 安装完成后关闭窗口，重新运行此脚本
    echo.
    start https://www.python.org/downloads/
    pause
    exit /b 1
)

REM ================================
REM 步骤 2: 检查 pip
REM ================================
echo.
echo [步骤 2/4] 检查 pip...
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [错误] pip 未找到，Python 可能未正确安装
    pause
    exit /b 1
)
echo [✓] pip 已安装

REM ================================
REM 步骤 3: 安装依赖
REM ================================
echo.
echo [步骤 3/4] 安装项目依赖...
echo 这可能需要几分钟，请耐心等待...
echo.

pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
if %errorlevel% neq 0 (
    echo [!] 依赖安装遇到问题，尝试使用官方源...
    pip install -r requirements.txt
)

if %errorlevel% equ 0 (
    echo [✓] 依赖安装完成
) else (
    echo [错误] 依赖安装失败
    pause
    exit /b 1
)

REM ================================
REM 步骤 4: 创建配置文件
REM ================================
echo.
echo [步骤 4/4] 创建配置文件...
if not exist .env (
    copy .env.example .env >nul
    echo [✓] 配置文件已创建 (.env)
) else (
    echo [✓] 配置文件已存在
)

REM 创建报告目录
if not exist reports (
    mkdir reports
    echo [✓] 报告目录已创建
)

REM ================================
REM 创建桌面快捷方式
REM ================================
echo.
echo 正在创建桌面快捷方式...

set "SCRIPT_PATH=%~dp0run.bat"
set "DESKTOP_DIR=%USERPROFILE%\Desktop"
set "SHORTCUT_PATH=%DESKTOP_DIR%\AI Video Monitor.lnk"

powershell -Command "$WshShell = New-Object -ComObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%SHORTCUT_PATH%'); $Shortcut.TargetPath = '%SCRIPT_PATH%'; $Shortcut.WorkingDirectory = '%~dp0'; $Shortcut.Description = 'AI Video Monitor - 行业监控启动器'; $Shortcut.Save()"

if %errorlevel% equ 0 (
    echo [✓] 桌面快捷方式已创建
) else (
    echo [!] 无法创建桌面快捷方式（可能需要管理员权限）
)

REM ================================
REM 测试运行
REM ================================
echo.
echo ========================================
echo   安装完成！正在进行首次测试运行...
echo ========================================
echo.

python main.py --once

if %errorlevel% equ 0 (
    echo.
    echo ========================================
    echo   🎉 恭喜！所有配置已完成！
    echo ========================================
    echo.
    echo 下一步操作:
    echo  1. 查看生成的报告：reports\ 目录
    echo  2. 双击桌面上的快捷方式快速启动
    echo  3. 编辑 .env 文件自定义配置
    echo.
    echo 如需设置每天自动运行，请执行:
    echo   setup_task.bat
    echo.
) else (
    echo.
    echo [!] 测试运行遇到问题
    echo 请检查错误信息或联系支持
)

echo.
echo 按任意键查看生成的报告...
pause >nul

REM 打开最新报告
for /f "delims=" %%i in ('dir /b /o-d reports\*.md ^| findstr /v "^$"') do (
    set "LATEST_REPORT=%%i"
    goto :found
)
:found
if defined LATEST_REPORT (
    echo 打开报告：%LATEST_REPORT%
    start "" "reports\%LATEST_REPORT%"
)

pause
