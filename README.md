# AI Video Monitor - 行业监控工具

🎬 自动监控 AI 视频行业动态的定时任务系统，每日生成行业报告。

## 功能特点

- ✅ **多平台监控**: AI 视频平台（即梦、可灵、海螺等）+ 短视频平台（抖音、快手、小红书）
- ✅ **定时任务**: 每日自动生成行业日报
- ✅ **Markdown 报告**: 清晰易读的行业动态汇总
- ✅ **易于扩展**: 支持添加新的监控源

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置文件

复制环境变量配置示例：

```bash
copy .env.example .env
```

根据需要修改 `.env` 文件中的配置：

```ini
# 报告输出目录
REPORT_OUTPUT_DIR=./reports

# 定时任务执行时间 (每天 9:00)
SCHEDULE_TIME=09:00

# 时区
TIMEZONE=Asia/Shanghai
```

### 3. 运行程序

#### 单次执行（测试用）

```bash
python main.py --once
```

#### 定时任务模式（生产环境）

```bash
python main.py
```

程序会按照配置的时间（默认每天早上 9 点）自动执行监控任务。

## 项目结构

```
ai-video-monitor/
├── main.py              # 主程序入口
├── config.py            # 配置文件
├── collector.py         # 数据采集模块
├── report_generator.py  # 报告生成模块
├── requirements.txt     # Python 依赖
├── .env.example         # 环境变量示例
├── .gitignore           # Git 忽略文件
└── reports/             # 生成的报告目录
    └── ai_video_daily_YYYYMMDD.md
```

## 监控平台

### AI 视频平台
- 即梦 AI
- 可灵 AI
- 海螺 AI
- Runway
- Pika Labs
- Luma AI

### 短视频平台
- 抖音创作者中心
- 快手创作者平台
- 小红书创作中心

### 社交平台
- 知乎（AI 视频话题）
- 微博（AI 视频热搜）

## 自定义配置

### 添加新的监控源

编辑 `config.py` 中的 `PLATFORMS` 字典：

```python
PLATFORMS = {
    'your_category': {
        'name': '你的分类名称',
        'sources': [
            {
                'name': '平台名称',
                'url': 'https://example.com',
                'type': 'official'  # 或 search
            }
        ]
    }
}
```

### 修改执行时间

在 `.env` 文件中修改 `SCHEDULE_TIME`：

```ini
# 改为每天晚上 8 点
SCHEDULE_TIME=20:00
```

### 使用 Cron 表达式

如果需要更复杂的调度，可以修改 `main.py`：

```python
from apscheduler.triggers.cron import CronTrigger

# 每周一早上 9 点执行
scheduler.add_job(
    run_monitor,
    CronTrigger(day_of_week='mon', hour=9, minute=0),
    id='weekly_monitor'
)

# 每小时执行一次
scheduler.add_job(
    run_monitor,
    CronTrigger(hour='*'),
    id='hourly_monitor'
)
```

## 部署建议

### Windows 系统

使用任务计划程序：

1. 打开"任务计划程序"
2. 创建基本任务
3. 设置触发器（每天执行时间）
4. 操作：启动程序
   - 程序：`python.exe`
   - 参数：`main.py --once`
   - 起始于：`d:\Qwork\ai-video-monitor`

### Linux/Mac 系统

使用 crontab：

```bash
crontab -e
```

添加以下行（每天早上 9 点执行）：

```
0 9 * * * cd /path/to/ai-video-monitor && python main.py --once
```

### Docker 部署（可选）

创建 Dockerfile：

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
CMD ["python", "main.py"]
```

## 注意事项

1. **网络请求**: 部分网站可能有反爬机制，请合理使用请求延迟
2. **数据准确性**: 网页结构变化可能导致解析失败，需要定期维护
3. **合法合规**: 仅用于个人学习和研究，请勿用于商业用途
4. **代理配置**: 如需使用代理，在 `.env` 中配置代理地址

## 故障排查

### 采集不到数据

- 检查网络连接
- 查看网站是否可正常访问
- 检查网站的 robots.txt 文件
- 可能需要更新解析逻辑

### 报告无法生成

- 确保 `reports/` 目录存在且有写入权限
- 检查磁盘空间

## 技术栈

- Python 3.8+
- APScheduler (定时任务)
- BeautifulSoup4 (HTML 解析)
- Requests (HTTP 请求)
- Jinja2 (模板引擎)

## License

MIT License

---

*Made with ❤️ for AI Video Creators*
