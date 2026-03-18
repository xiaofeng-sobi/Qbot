"""
AI Video Monitor - 配置模块
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 基础目录
BASE_DIR = Path(__file__).parent
REPORT_OUTPUT_DIR = Path(os.getenv('REPORT_OUTPUT_DIR', BASE_DIR / 'reports'))

# 确保报告目录存在
REPORT_OUTPUT_DIR.mkdir(exist_ok=True)

# 定时任务配置
SCHEDULE_TIME = os.getenv('SCHEDULE_TIME', '09:00')
TIMEZONE = os.getenv('TIMEZONE', 'Asia/Shanghai')

# 请求配置
REQUEST_DELAY = float(os.getenv('REQUEST_DELAY', '2'))
PROXY_ENABLED = os.getenv('PROXY_ENABLED', 'false').lower() == 'true'
PROXY_HTTP = os.getenv('PROXY_HTTP')
PROXY_HTTPS = os.getenv('PROXY_HTTPS')

# 请求头配置
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
    'Accept-Encoding': 'gzip, deflate, br',
    'Connection': 'keep-alive',
}

# 监控平台配置
PLATFORMS = {
    'ai_video': {
        'name': 'AI 视频平台',
        'sources': [
            {
                'name': '即梦 AI',
                'url': 'https://dreamina.jianying.com/',
                'type': 'official'
            },
            {
                'name': '可灵 AI',
                'url': 'https://klingai.kuaishou.com/',
                'type': 'official'
            },
            {
                'name': '海螺 AI',
                'url': 'https://hailuoai.com/',
                'type': 'official'
            },
            {
                'name': 'Runway',
                'url': 'https://runwayml.com/',
                'type': 'official'
            },
            {
                'name': 'Pika Labs',
                'url': 'https://pika.art/',
                'type': 'official'
            },
            {
                'name': 'Luma AI',
                'url': 'https://lumalabs.ai/',
                'type': 'official'
            }
        ]
    },
    'short_video': {
        'name': '短视频平台',
        'sources': [
            {
                'name': '抖音创作者中心',
                'url': 'https://creator.douyin.com/',
                'type': 'official'
            },
            {
                'name': '快手创作者平台',
                'url': 'https://cp.kuaishou.com/',
                'type': 'official'
            },
            {
                'name': '小红书创作中心',
                'url': 'https://creator.xiaohongshu.com/',
                'type': 'official'
            }
        ]
    },
    'social': {
        'name': '社交平台',
        'sources': [
            {
                'name': '知乎 - AI 视频话题',
                'url': 'https://www.zhihu.com/search?q=AI 视频 创作&type=content',
                'type': 'search'
            },
            {
                'name': '微博 - AI 视频热搜',
                'url': 'https://s.weibo.com/weibo?q=AI 视频',
                'type': 'search'
            }
        ]
    }
}

# 搜索关键词
SEARCH_KEYWORDS = [
    'AI 视频',
    'AI 生成视频',
    '文生视频',
    '图生视频',
    'AI 动画',
    'Sora',
    '即梦',
    '可灵',
    '海螺 AI',
    'Runway Gen',
    'Pika',
    'Luma Dream Machine',
    'AI 视频教程',
    'AI 视频玩法'
]
