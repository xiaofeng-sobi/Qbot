"""
AI Video Monitor - 数据采集模块
负责从各个平台抓取最新动态信息
"""
import requests
from bs4 import BeautifulSoup
import time
from typing import List, Dict
from config import HEADERS, REQUEST_DELAY, PLATFORMS
import re
from datetime import datetime


class DataCollector:
    """数据采集器"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update(HEADERS)
        self.results = []
    
    def fetch_page(self, url: str) -> str:
        """获取网页内容"""
        try:
            print(f"  → 抓取：{url}")
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            time.sleep(REQUEST_DELAY)  # 避免请求过快
            return response.text
        except Exception as e:
            print(f"  ✗ 抓取失败：{url} - {str(e)}")
            return ""
    
    def parse_douyin_creator(self, html: str) -> List[Dict]:
        """解析抖音创作者中心"""
        items = []
        try:
            soup = BeautifulSoup(html, 'lxml')
            # 查找教程和公告相关元素
            titles = soup.find_all(['h3', 'h4', 'div'], class_=re.compile(r'title|name', re.I))
            for title in titles[:10]:  # 限制数量
                text = title.get_text(strip=True)
                if text and len(text) < 100:
                    items.append({
                        'platform': '抖音',
                        'title': text,
                        'type': '教程/公告',
                        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    })
        except Exception as e:
            print(f"  ✗ 解析失败：{str(e)}")
        return items
    
    def parse_kuaishou_creator(self, html: str) -> List[Dict]:
        """解析快手创作者平台"""
        items = []
        try:
            soup = BeautifulSoup(html, 'lxml')
            titles = soup.find_all(['h3', 'h4', 'p'], class_=re.compile(r'title|info', re.I))
            for title in titles[:10]:
                text = title.get_text(strip=True)
                if text and len(text) < 100:
                    items.append({
                        'platform': '快手',
                        'title': text,
                        'type': '教程/公告',
                        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    })
        except Exception as e:
            print(f"  ✗ 解析失败：{str(e)}")
        return items
    
    def parse_xiaohongshu_creator(self, html: str) -> List[Dict]:
        """解析小红书创作中心"""
        items = []
        try:
            soup = BeautifulSoup(html, 'lxml')
            titles = soup.find_all(['h3', 'h4', 'div'], class_=re.compile(r'title|card', re.I))
            for title in titles[:10]:
                text = title.get_text(strip=True)
                if text and len(text) < 100:
                    items.append({
                        'platform': '小红书',
                        'title': text,
                        'type': '教程/公告',
                        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    })
        except Exception as e:
            print(f"  ✗ 解析失败：{str(e)}")
        return items
    
    def parse_ai_video_platform(self, html: str, platform_name: str) -> List[Dict]:
        """解析 AI 视频平台"""
        items = []
        try:
            soup = BeautifulSoup(html, 'lxml')
            
            # 查找新闻、更新、博客等元素
            selectors = [
                ('h1', ''), ('h2', ''), ('h3', ''),
                ('div', re.compile(r'news|update|blog|post|article', re.I)),
                ('a', re.compile(r'news|update|blog|post|article', re.I)),
            ]
            
            for tag, pattern in selectors:
                elements = soup.find_all(tag, class_=pattern) if pattern else soup.find_all(tag)
                for elem in elements[:5]:
                    text = elem.get_text(strip=True)
                    if text and 10 < len(text) < 200:
                        # 过滤掉导航菜单等无关内容
                        if any(kw in text.lower() for kw in ['new', 'update', 'release', 'model', 'ai', 'video']):
                            items.append({
                                'platform': platform_name,
                                'title': text,
                                'type': '平台更新',
                                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                            })
        except Exception as e:
            print(f"  ✗ 解析失败：{str(e)}")
        return items
    
    def collect_from_platform(self, platform_info: Dict) -> List[Dict]:
        """从指定平台收集信息"""
        all_items = []
        platform_name = platform_info['name']
        
        for source in platform_info['sources']:
            print(f"\n[{platform_name}] 正在抓取：{source['name']}")
            html = self.fetch_page(source['url'])
            
            if not html:
                continue
            
            # 根据平台类型选择解析器
            if 'douyin' in source['url']:
                items = self.parse_douyin_creator(html)
            elif 'kuaishou' in source['url']:
                items = self.parse_kuaishou_creator(html)
            elif 'xiaohongshu' in source['url']:
                items = self.parse_xiaohongshu_creator(html)
            else:
                items = self.parse_ai_video_platform(html, source['name'])
            
            all_items.extend(items)
            print(f"  ✓ 找到 {len(items)} 条信息")
        
        return all_items
    
    def collect_all(self) -> List[Dict]:
        """收集所有平台的信息"""
        print("=" * 60)
        print("开始采集 AI 视频行业动态...")
        print("=" * 60)
        
        all_results = []
        
        for category, platform_info in PLATFORMS.items():
            print(f"\n{'='*60}")
            print(f"类别：{platform_info['name']}")
            print(f"{'='*60}")
            
            items = self.collect_from_platform(platform_info)
            all_results.extend(items)
        
        print(f"\n{'='*60}")
        print(f"采集完成！共找到 {len(all_results)} 条信息")
        print(f"{'='*60}")
        
        return all_results


if __name__ == '__main__':
    # 测试采集
    collector = DataCollector()
    results = collector.collect_all()
    
    # 打印结果
    print("\n\n=== 采集结果预览 ===\n")
    for i, item in enumerate(results[:20], 1):
        print(f"{i}. [{item['platform']}] {item['title']}")
