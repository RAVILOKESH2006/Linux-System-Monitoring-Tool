import psutil
import time
import logging
from datetime import datetime
import sys

# ==========================================
# Configuration
# ==========================================
CPU_LIMIT = 85.0  # CPU usage threshold in percentage
RAM_LIMIT = 80.0  # RAM usage threshold in percentage
LOG_FILE = "system_performance.log"
CHECK_INTERVAL_SEC = 5  # How often to check (in seconds)

# ==========================================
# Setup Logging
# ==========================================
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

def monitor_system():
    print("==========================================")
    print("🚀 Linux System Monitoring Tool Started")
    print(f"📄 Logging to: {LOG_FILE}")
    print(f"⚠️  Alert Limits -> CPU: {CPU_LIMIT}%, RAM: {RAM_LIMIT}%")
    print("Press Ctrl+C to exit.")
    print("==========================================\n")
    
    try:
        while True:
            # psutil.cpu_percent(interval=1) blocks for 1 sec to calculate CPU accurately
            cpu_usage = psutil.cpu_percent(interval=1)
            ram = psutil.virtual_memory()
            ram_usage = ram.percent
            
            # Log current performance
            status_msg = f"CPU: {cpu_usage}% | RAM: {ram_usage}% ({ram.used // (1024**2)}MB / {ram.total // (1024**2)}MB)"
            logging.info(status_msg)
            
            # Console output for quick viewing
            sys.stdout.write(f"\r{datetime.now().strftime('%H:%M:%S')} - {status_msg}")
            sys.stdout.flush()
            
            # 🚨 Check for CPU Alert
            if cpu_usage > CPU_LIMIT:
                alert_msg = f"\n[ALERT] High CPU Usage detected: {cpu_usage}% (Limit: {CPU_LIMIT}%)"
                print(alert_msg)
                logging.warning(alert_msg.strip())
                
            # 🚨 Check for RAM Alert
            if ram_usage > RAM_LIMIT:
                alert_msg = f"\n[ALERT] High RAM Usage detected: {ram_usage}% (Limit: {RAM_LIMIT}%)"
                print(alert_msg)
                logging.warning(alert_msg.strip())
                
            # Wait for the next check interval
            time.sleep(max(0, CHECK_INTERVAL_SEC - 1))
            
    except KeyboardInterrupt:
        print("\n\n🛑 Monitoring stopped by user.")
        logging.info("Monitoring stopped by user.")
        sys.exit(0)

if __name__ == "__main__":
    # Ensure psutil is installed before running
    if not 'psutil' in sys.modules:
        print("Please install psutil: pip install psutil")
        sys.exit(1)
        
    monitor_system()
