import subprocess
import sys
from datetime import datetime

print(f"Pipeline started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


scripts = ['extract.py', 'transform.py', 'load.py', 'queries.py', 'charts.py']

for script in scripts:
    print(f"Running {script}...")
    result = subprocess.run([sys.executable, script], capture_output=False)
    if result.returncode != 0:
        print(f"Error in {script} — pipeline stopped.")
        break
    print(f"{script} completed successfully")

   
print(f"Pipeline finished at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
