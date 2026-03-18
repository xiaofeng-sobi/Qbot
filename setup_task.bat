@echo off
chcp 65001 >nul
title AI Video Monitor - 设置 Windows 定时任务

echo ========================================
echo   设置每天自动运行
echo ========================================
echo.

REM 获取 Python 路径
for /f "delims=" %%i in ('where python') do set PYTHON_PATH=%%i

echo 检测到 Python: %PYTHON_PATH%
echo.

set /p schedule_time="请输入每天执行时间 (格式：HH:MM，例如 09:00): "
if "%schedule_time%"=="" set schedule_time=09:00

echo.
echo 正在创建 Windows 定时任务...
echo 任务名称：AI Video Monitor
echo 执行时间：每天 %schedule_time%
echo.

REM 创建定时任务
schtasks /Create /TN "AI Video Monitor" /TR "\"%PYTHON_PATH%\" \"%~dp0main.py\" --once" /SC DAILY /ST %schedule_time% /RL HIGHEST /F

if %errorlevel% equ 0 (
    echo.
    echo ========================================
    echo   ✓ 定时任务创建成功！
    echo ========================================
    echo.
    echo 任务详情:
    echo  - 名称：AI Video Monitor
    echo  - 频率：每天执行
    echo  - 时间：%schedule_time%
    echo  - 位置：控制面板 → 管理工具 → 任务计划程序
    echo.
    echo 如需修改或删除:
    echo  1. 打开"任务计划程序"
    echo  2. 找到"AI Video Monitor"任务
    echo  3. 右键进行编辑或删除
    echo.
) else (
    echo.
    echo [错误] 创建失败，可能需要管理员权限
    echo.
    echo 请以管理员身份重新运行此脚本:
    echo  1. 右键点击此文件
    echo  2. 选择"以管理员身份运行"
    echo.
)

pause
