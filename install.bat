@echo off
chcp 65001 >nul
echo ========================================
echo   AI Video Monitor - 快速安装脚本
echo ========================================
echo.

REM 检查 Python 是否已安装
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [错误] 未检测到 Python，请先安装 Python 3.8+
    echo.
    echo 下载地址：https://www.python.org/downloads/
    echo 安装时请勾选 "Add Python to PATH"
    echo.
    pause
    exit /b 1
)

echo [✓] Python 已安装
python --version
echo.

REM 检查依赖是否已安装
echo 正在安装项目依赖...
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
if %errorlevel% neq 0 (
    echo [错误] 依赖安装失败
    pause
    exit /b 1
)

echo.
echo [✓] 依赖安装完成
echo.

REM 创建配置文件
if not exist .env (
    echo 正在创建配置文件...
    copy .env.example .env >nul
    echo [✓] 配置文件已创建 (.env)
    echo.
) else (
    echo [✓] 配置文件已存在
    echo.
)

REM 创建报告目录
if not exist reports (
    mkdir reports
    echo [✓] 报告目录已创建 (reports/)
    echo.
)

echo ========================================
echo   安装完成！
echo ========================================
echo.
echo 下一步操作:
echo 1. 编辑 .env 文件配置您的参数（可选）
echo 2. 运行以下命令测试:
echo    python main.py --once
echo.
echo 或使用定时任务模式:
echo    python main.py
echo.
pause
