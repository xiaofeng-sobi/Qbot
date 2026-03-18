"""
AI Video Monitor - 主程序
整合数据采集和报告生成，支持定时任务调度
"""
import sys
from datetime import datetime
from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger
from config import SCHEDULE_TIME, TIMEZONE
from collector import DataCollector
from report_generator import ReportGenerator


def run_monitor():
    """执行监控任务"""
    print(f"\n{'='*60}")
    print(f"开始执行 AI 视频行业监控任务")
    print(f"时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}")
    
    try:
        # 1. 数据采集
        collector = DataCollector()
        items = collector.collect_all()
        
        if not items:
            print("\n⚠️ 未采集到任何信息，可能是网络问题或网站结构变化")
            return
        
        # 2. 生成报告
        generator = ReportGenerator()
        output_path = generator.generate_and_save(items)
        
        print(f"\n✓ 任务完成！")
        print(f"  - 采集信息：{len(items)} 条")
        print(f"  - 报告路径：{output_path}")
        
    except Exception as e:
        print(f"\n✗ 任务执行失败：{str(e)}")
        import traceback
        traceback.print_exc()


def start_scheduler():
    """启动定时任务调度器"""
    scheduler = BlockingScheduler(timezone=TIMEZONE)
    
    # 解析定时配置 (格式：HH:MM)
    hour, minute = map(int, SCHEDULE_TIME.split(':'))
    
    # 添加定时任务
    scheduler.add_job(
        run_monitor,
        CronTrigger(hour=hour, minute=minute),
        id='daily_monitor',
        name='AI 视频行业监控日报'
    )
    
    print("=" * 60)
    print("🎬 AI Video Monitor - 定时任务已启动")
    print("=" * 60)
    print(f"⏰ 执行时间：每天 {SCHEDULE_TIME}")
    print(f"🌍 时区：{TIMEZONE}")
    print(f"📁 报告目录：reports/")
    print("=" * 60)
    print("\n按 Ctrl+C 退出...\n")
    
    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        print("\n\n正在关闭调度器...")
        scheduler.shutdown()
        print("再见！👋")


def main():
    """主函数"""
    if len(sys.argv) > 1 and sys.argv[1] == '--once':
        # 仅执行一次模式
        print("运行模式：单次执行")
        run_monitor()
    else:
        # 定时任务模式
        print("运行模式：定时任务")
        start_scheduler()


if __name__ == '__main__':
    main()
