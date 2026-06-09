import time
import subprocess
import os

print("Starting Smart Agriculture Monitoring System")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SIMULATOR_PATH = os.path.join(BASE_DIR, "python_simulation", "simulator.py")

while True:

    subprocess.run(
        ["python", SIMULATOR_PATH]
    )

    print("Sensor data logged successfully")

    time.sleep(10)