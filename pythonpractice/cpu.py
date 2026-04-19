import psutil
import time

THRESHOLD = 80 

def cpu():
    print("Monitoring CPU usage... (Press Ctrl+C to stop)")

    try:
        while True:
            cpu_usage = psutil.cpu_percent(interval=1)

            
            if cpu_usage > THRESHOLD:
                print(f"Alert! CPU usage exceeds threshold: {cpu_usage}%")

           

            time.sleep(1)

    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")

    except Exception as e:
        print("An error occurred while monitoring CPU:", str(e))

cpu()