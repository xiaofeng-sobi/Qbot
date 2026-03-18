"""
AI Video Monitor - 报告生成模块
负责生成 Markdown 格式的行业动态报告
"""
from datetime import datetime
from pathlib import Path
from typing import List, Dict
from config import REPORT_OUTPUT_DIR


class ReportGenerator:
    """报告生成器"""
    
    def __init__(self):
        self.output_dir = REPORT_OUTPUT_DIR
    
    def group_by_platform(self, items: List[Dict]) -> Dict[str, List[Dict]]:
        """按平台分组"""
        grouped = {}
        for item in items:
            platform = item['platform']
            if platform not in grouped:
                grouped[platform] = []
            grouped[platform].append(item)
        return grouped
    
    def generate_markdown(self, items: List[Dict], date: str = None) -> str:
        """生成 Markdown 格式报告"""
        if not date:
            date = datetime.now().strftime('%Y-%m-%d')
        
        # 按平台分组
        grouped = self.group_by_platform(items)
        
        # 构建报告内容
        md_content = f"""# 🎬 AI 视频行业动态日报

**报告日期**: {date}  
**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  
**信息总数**: {len(items)} 条

---

## 📊 目录

"""
        
        # 生成目录
        for idx, (platform, platform_items) in enumerate(grouped.items(), 1):
            md_content += f"{idx}. [{platform}](#{platform.lower()}) - {len(platform_items)} 条\n"
        
        md_content += "\n---\n\n"
        
        # 生成各平台详细内容
        for platform, platform_items in grouped.items():
            emoji = self._get_platform_emoji(platform)
            md_content += f"## {emoji} {platform}\n\n"
            
            for i, item in enumerate(platform_items, 1):
                md_content += f"### {i}. {item['title']}\n\n"
                md_content += f"- **类型**: {item['type']}\n"
                md_content += f"- **时间**: {item['timestamp']}\n\n"
                md_content += "---\n\n"
        
        # 添加总结
        md_content += f"""## 📝 今日总结

本次采集共获取到 **{len(items)}** 条 AI 视频行业相关信息，涵盖：

- AI 视频平台模型更新
- 短视频平台创作教程
- 社交平台玩法分享

建议关注重点平台的官方公告和热门教程，及时把握行业动态。

---

*本报告由 AI Video Monitor 自动生成*
"""
        
        return md_content
    
    def _get_platform_emoji(self, platform: str) -> str:
        """根据平台名称返回对应的 emoji"""
        emoji_map = {
            '即梦 AI': '🎨',
            '可灵 AI': '🤖',
            '海螺 AI': '🐚',
            'Runway': '🎬',
            'Pika Labs': '✨',
            'Luma AI': '💡',
            '抖音': '🎵',
            '快手': '📹',
            '小红书': '📕',
            '知乎': '📖',
            '微博': '🌐'
        }
        return emoji_map.get(platform, '📌')
    
    def save_report(self, content: str, filename: str = None) -> Path:
        """保存报告到文件"""
        if not filename:
            filename = f"ai_video_daily_{datetime.now().strftime('%Y%m%d')}.md"
        
        output_path = self.output_dir / filename
        output_path.write_text(content, encoding='utf-8')
        
        print(f"\n✓ 报告已保存至：{output_path}")
        return output_path
    
    def generate_and_save(self, items: List[Dict]) -> Path:
        """生成并保存报告"""
        date = datetime.now().strftime('%Y-%m-%d')
        content = self.generate_markdown(items, date)
        return self.save_report(content)


if __name__ == '__main__':
    # 测试报告生成
    test_data = [
        {
            'platform': '即梦 AI',
            'title': '即梦 2.0 模型发布，支持更高质量的视频生成',
            'type': '平台更新',
            'timestamp': '2024-01-15 10:30:00'
        },
        {
            'platform': '抖音',
            'title': 'AI 视频创作教程：如何使用即梦制作爆款视频',
            'type': '教程/公告',
            'timestamp': '2024-01-15 09:15:00'
        },
        {
            'platform': '可灵 AI',
            'title': '可灵大模型升级，新增多种视频风格',
            'type': '平台更新',
            'timestamp': '2024-01-15 11:00:00'
        }
    ]
    
    generator = ReportGenerator()
    content = generator.generate_markdown(test_data)
    print(content)
    
    # 保存报告
    output_path = generator.save_report(content)
    print(f"报告已保存：{output_path}")
