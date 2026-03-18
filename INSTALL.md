# AI Video Monitor - 安装和运行指南

## 📋 前置要求

- **Python 3.8 或更高版本**
- **pip** (Python 包管理器)

## 🔧 安装步骤

### 步骤 1: 安装 Python

#### Windows 系统

1. 访问 Python 官网：https://www.python.org/downloads/
2. 下载最新版本的 Python 安装包
3. **重要**: 安装时勾选 "Add Python to PATH"
4. 按照安装向导完成安装

验证安装：
```bash
python --version
pip --version
```

#### Windows 系统（使用 Microsoft Store）

1. 打开 Microsoft Store
2. 搜索 "Python 3.11"
3. 点击安装

### 步骤 2: 安装项目依赖

在项目目录中打开命令行（PowerShell 或 CMD），执行：

```bash
cd d:\Qwork\ai-video-monitor
pip install -r requirements.txt
```

如果下载速度慢，可以使用国内镜像：

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 步骤 3: 配置环境变量

复制配置文件：

```bash
copy .env.example .env
```

或者直接编辑 `.env` 文件，设置您喜欢的配置。

## 🚀 运行方式

### 方式 1: 单次执行（测试用）

```bash
python main.py --once
```

这会立即执行一次数据采集和报告生成。

### 方式 2: 定时任务模式（长期使用）

```bash
python main.py
```

程序会持续运行，每天在指定时间自动执行监控任务。

按 `Ctrl+C` 可以退出程序。

## ⏰ 设置 Windows 定时任务（推荐）

如果您不想让程序一直运行，可以使用 Windows 任务计划程序：

### 方法 1: 使用图形界面

1. 按 `Win + R`，输入 `taskschd.msc`，回车
2. 点击右侧的 "创建基本任务..."
3. 输入任务名称：`AI Video Monitor`
4. 触发器选择："每天"
5. 设置时间：例如 `09:00`
6. 操作选择："启动程序"
7. 填写：
   - 程序/脚本：`python.exe`（填写完整路径，如 `C:\Users\你的用户名\AppData\Local\Programs\Python\Python311\python.exe`）
   - 添加参数：`main.py --once`
   - 起始于：`d:\Qwork\ai-video-monitor`
8. 完成

### 方法 2: 使用命令行快速创建

以管理员身份打开 PowerShell，执行：

```powershell
$pythonPath = (Get-Command python).Source
schtasks /Create /TN "AI Video Monitor" /TR "\"$pythonPath\" \"d:\Qwork\ai-video-monitor\main.py\" --once" /SC DAILY /ST 09:00 /RL HIGHEST
```

查看已创建的任务：
```powershell
schtasks /Query /TN "AI Video Monitor"
```

删除任务：
```powershell
schtasks /Delete /TN "AI Video Monitor" /F
```

## 📁 输出文件

生成的报告保存在 `reports/` 目录：

```
reports/
└── ai_video_daily_20240115.md
```

使用文本编辑器或 Markdown 阅读器打开查看。

## 🔍 故障排查

### 问题 1: "python 不是内部或外部命令"

**解决方案**: 
- 重新安装 Python，确保勾选 "Add Python to PATH"
- 或者使用 Python 的完整路径，例如：
  ```bash
  C:\Python311\python.exe main.py --once
  ```

### 问题 2: 依赖安装失败

**解决方案**:
```bash
# 升级 pip
python -m pip install --upgrade pip

# 再次尝试安装
pip install -r requirements.txt
```

### 问题 3: 采集不到数据

可能原因：
- 网络连接问题
- 网站结构变化
- 反爬虫机制

**解决方案**:
- 检查网络连接
- 增加请求延迟（修改 `.env` 中的 `REQUEST_DELAY`）
- 检查目标网站是否可正常访问

### 问题 4: 编码问题

**解决方案**:
确保 `.env` 文件使用 UTF-8 编码保存。

## 📝 自定义建议

### 只监控特定平台

编辑 `config.py`，注释掉不需要的平台：

```python
PLATFORMS = {
    'ai_video': {  # 只保留这个
        'name': 'AI 视频平台',
        'sources': [...]
    },
    # 'short_video': {...}  # 注释掉
    # 'social': {...}  # 注释掉
}
```

### 更改报告文件名格式

编辑 `report_generator.py` 中的 `save_report` 方法。

### 添加邮件推送功能

可以参考以下代码框架：

```python
import smtplib
from email.mime.text import MIMEText

def send_email(content, to_email):
    msg = MIMEText(content, 'html', 'utf-8')
    msg['Subject'] = 'AI 视频行业动态日报'
    msg['From'] = 'your_email@example.com'
    msg['To'] = to_email
    
    with smtplib.SMTP('smtp.example.com', 587) as server:
        server.starttls()
        server.login('your_email', 'your_password')
        server.send_message(msg)
```

## 💡 最佳实践

1. **首次运行**: 先使用 `--once` 参数测试，确保一切正常
2. **定期检查**: 每周检查一次报告质量
3. **维护更新**: 关注目标网站的变化，及时更新解析逻辑
4. **备份报告**: 定期备份 `reports/` 目录

## 📞 获取帮助

如有问题，请检查：
1. `README.md` 文档
2. 程序输出的错误信息
3. Python 版本是否满足要求（3.8+）

---

祝您使用愉快！🎉
