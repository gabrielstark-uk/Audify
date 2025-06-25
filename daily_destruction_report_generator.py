#!/usr/bin/env python3
"""
Daily Destruction Report Generator
Automatically generates comprehensive daily reports with exact device locations
"""

import schedule
import time
import datetime
import logging
from comprehensive_device_destruction_reporter import generate_daily_report, get_destruction_reporter

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class DailyReportGenerator:
    """Automated daily report generation system"""
    
    def __init__(self):
        self.reporter = get_destruction_reporter()
        logger.critical("📊 DAILY REPORT GENERATOR INITIALIZED")
    
    def generate_daily_report(self):
        """Generate comprehensive daily destruction report"""
        try:
            today = datetime.date.today()
            logger.critical(f"📊 GENERATING DAILY REPORT FOR {today}")
            
            report_file = generate_daily_report(today)
            
            if report_file:
                logger.critical(f"📊 DAILY REPORT GENERATED: {report_file}")
                
                # Get statistics
                stats = self.reporter.get_destruction_statistics()
                logger.critical(f"📊 TOTAL DEVICES DESTROYED: {stats['total_destructions']}")
                logger.critical(f"📊 TOTAL POWER USED: {stats['total_power_used']:.2f}W")
                logger.critical(f"📊 AVERAGE RESPONSE TIME: {stats['average_response_time']:.2f}ms")
                
                # Log device type breakdown
                for device_type, count in stats['device_type_breakdown'].items():
                    logger.critical(f"📊 {device_type}: {count} devices destroyed")
                
                return report_file
            else:
                logger.info("📊 No devices destroyed today - no report generated")
                return None
                
        except Exception as e:
            logger.error(f"❌ Error generating daily report: {e}")
            return None
    
    def generate_hourly_summary(self):
        """Generate hourly destruction summary"""
        try:
            stats = self.reporter.get_destruction_statistics()
            logger.info(f"📊 HOURLY SUMMARY - Total Destroyed: {stats['total_destructions']}")
        except Exception as e:
            logger.error(f"❌ Error generating hourly summary: {e}")
    
    def start_scheduled_reporting(self):
        """Start automated scheduled reporting"""
        # Schedule daily report generation at midnight
        schedule.every().day.at("00:01").do(self.generate_daily_report)
        
        # Schedule hourly summaries
        schedule.every().hour.do(self.generate_hourly_summary)
        
        logger.critical("⏰ SCHEDULED REPORTING ACTIVATED")
        logger.critical("⏰ Daily reports at 00:01, hourly summaries every hour")
        
        while True:
            schedule.run_pending()
            time.sleep(60)  # Check every minute

def manual_daily_report():
    """Generate manual daily report for today"""
    generator = DailyReportGenerator()
    return generator.generate_daily_report()

if __name__ == "__main__":
    # Start automated reporting system
    generator = DailyReportGenerator()
    
    # Generate immediate report for today
    logger.critical("📊 GENERATING IMMEDIATE DAILY REPORT")
    report_file = generator.generate_daily_report()
    
    if report_file:
        logger.critical(f"📊 REPORT AVAILABLE: {report_file}")
    
    # Start scheduled reporting
    generator.start_scheduled_reporting()