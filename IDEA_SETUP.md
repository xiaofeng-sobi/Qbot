# 在 IntelliJ IDEA 中运行 AI Video Monitor

## 📋 前置准备

### 1. 安装 Python

1. 访问 https://www.python.org/downloads/
2. 下载并安装 Python 3.8+ (推荐 3.11 或更高版本)
3. **重要**: 安装时勾选 **"Add Python to PATH"**

验证安装：
```bash
python --version
```

### 2. 安装 Python 插件

IntelliJ IDEA Community Edition 需要安装 Python 插件：

1. 打开 IDEA
2. 按 `Ctrl + Alt + S` 打开设置
3. 进入 **Plugins** → **Marketplace**
4. 搜索 **"Python"**
5. 找到 **"Python Community Edition"** 插件
6. 点击 **Install**
7. 安装完成后重启 IDEA

---

## 🚀 导入项目

### 方法 1: 打开现有项目

1. 启动 IntelliJ IDEA
2. 点击 **Open** 或 **File → Open**
3. 选择目录：`d:\Qwork\ai-video-monitor`
4. 点击 **OK**

### 方法 2: 从版本控制获取（如果已上传到 GitHub）

1. **File → New → Project from Version Control**
2. 输入仓库地址
3. 克隆到本地

---

## ⚙️ 配置 Python 解释器

### 首次打开项目时

IDEA 会提示配置 Python 解释器：

1. 点击 **Configure Python Interpreter**
2. 选择 **System Interpreter**
3. 选择 Python 安装路径：
   - Windows 默认：`C:\Users\你的用户名\AppData\Local\Programs\Python\Python311\python.exe`
   - 或者选择自定义路径
4. 点击 **OK**

### 手动配置（如果未提示）

1. `Ctrl + Alt + S` 打开设置
2. **Project: ai-video-monitor → Python Interpreter**
3. 点击右上角齿轮图标 ⚙️
4. 选择 **Add...**
5. 选择 **System Interpreter**
6. 选择 Python 路径
7. 点击 **OK**

---

## 📦 安装依赖

### 方法 1: 使用 IDEA 图形界面

1. 在项目视图中找到 `requirements.txt`
2. 右键点击
3. 选择 **Install Requirements**

### 方法 2: 使用 Terminal

1. 在 IDEA 底部点击 **Terminal** 标签
2. 确保终端路径是项目目录 `d:\Qwork\ai-video-monitor`
3. 执行：
```bash
pip install -r requirements.txt
```

如果使用国内网络，可以用清华镜像：
```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

---

## ▶️ 运行程序

### 运行主程序（定时任务模式）

1. 在项目视图中找到 `main.py`
2. 右键点击 `main.py`
3. 选择 **Run 'main'** 或 **Debug 'main'**

### 运行单次测试

1. 右键点击 `main.py`
2. 选择 **Edit Configurations...**
3. 在 **Parameters** 栏输入：`--once`
4. 点击 **OK**
5. 再次右键运行

### 运行数据采集测试

1. 找到 `collector.py`
2. 右键点击
3. 选择 **Run 'collector'**

### 运行报告生成测试

1. 找到 `report_generator.py`
2. 右键点击
3. 选择 **Run 'report_generator'**

---

## 🔧 常用操作

### 查看运行结果

- 运行后在底部的 **Run** 窗口查看输出
- 生成的报告在 `reports/` 目录

### 调试代码

1. 在代码行号旁点击设置断点（红点）
2. 右键选择 **Debug 'main'**
3. 可以单步执行、查看变量值

### 修改配置

1. 打开 `.env` 文件
2. 修改参数：
```ini
SCHEDULE_TIME=09:00    # 执行时间
REPORT_OUTPUT_DIR=./reports
TIMEZONE=Asia/Shanghai
```

### 查看生成的报告

1. 在项目视图中展开 `reports` 目录
2. 双击最新的 `.md` 文件
3. IDEA 会显示 Markdown 预览

---

## ⏰ 在 IDEA 中设置定时提醒

如果您想让 IDEA 每天提醒您运行：

1. **File → Settings → Appearance & Behavior → Notifications**
2. 添加自定义提醒

或者使用 Windows 任务计划程序配合 IDEA：

```powershell
# 以管理员身份运行 PowerShell
$ideaPath = "C:\Program Files\JetBrains\IntelliJ IDEA Community Edition 2024.1.2\bin\idea64.exe"
$projectPath = "d:\Qwork\ai-video-monitor"

schtasks /Create /TN "AI Video Monitor with IDEA" /TR "\"$ideaPath\" \"$projectPath\" && python main.py --once" /SC DAILY /ST 09:00 /RL HIGHEST
```

---

## ❌ 常见问题

### 问题 1: 找不到 Python 解释器

**解决方案：**
- 确认 Python 已正确安装
- 检查 Python 是否添加到系统 PATH
- 在 IDEA 设置中手动指定 Python 路径

### 问题 2: 无法安装依赖

**解决方案：**
```bash
# 升级 pip
python -m pip install --upgrade pip

# 使用国内镜像
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 问题 3: 编码错误

**解决方案：**
- 确保 `.env` 文件使用 UTF-8 编码
- 在 IDEA 中：**File → File Properties → File Encoding → UTF-8**

### 问题 4: 运行时出现中文乱码

**解决方案：**
1. **Help → Edit Custom VM Options**
2. 添加：`-Dfile.encoding=UTF-8`
3. 重启 IDEA

---

## 💡 高效使用技巧

### 1. 创建运行快捷方式

为常用操作创建 Run Configuration：

1. **Run → Edit Configurations**
2. 点击 **+** 添加新的 Python 配置
3. 命名：`AI Monitor - Daily Run`
4. Script path: `$ProjectFileDir$/main.py`
5. Parameters: `--once`
6. Working directory: `$ProjectFileDir$`
7. 点击 **OK**

现在可以通过 **Shift + F10** 快速运行

### 2. 使用 Live Templates

创建常用代码片段：

1. **File → Settings → Editor → Live Templates**
2. 添加自定义模板

### 3. 版本控制

建议将项目上传到 Git：

1. **VCS → Create Git Repository**
2. 选择项目目录
3. **Git → Add** 添加文件
4. **Git → Commit** 提交更改

---

## 📞 获取帮助

如遇到问题：

1. 查看 **Event Log** 窗口
2. 检查 **Build Output**
3. 参考项目中的 `README.md` 和 `INSTALL.md`

---

祝使用愉快！🎉
