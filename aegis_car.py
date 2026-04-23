import time
import random

class AegisAutoGuard:
    def __init__(self):
        self.last_speed = 0
        self.max_acceleration = 30 # Max speed jump allowed in 1 second

    def monitor_speed(self, reported_speed):
        # Detecting Speed Spoofing: If speed jumps from 20 to 100 in 0.1s
        speed_diff = abs(reported_speed - self.last_speed)
        
        if speed_diff > self.max_acceleration:
            return "CRITICAL: SPEED SPOOFING DETECTED | BLOCKING CAN-BUS FRAME"
        
        self.last_speed = reported_speed
        return "SAFE"

def start_auto_monitor():
    shield = AegisAutoGuard()
    print("\n" + "="*55)
    print("      AEGIS AUTO-GUARD v2.1 | SPEED-SENSING ACTIVE")
    print("="*55 + "\n")

    # Simulation: Normal acceleration vs a Hack
    speed_readings = [0, 20, 45, 120, 60] # Look at 120! It's a huge jump.

    try:
        for speed in speed_readings:
            status = shield.monitor_speed(speed)
            if status == "SAFE":
                print(f"[CAR_LOG] CURRENT SPEED: {speed:3} KM/H | STATUS: {status}")
            else:
                print(f"[!] {status}")
            time.sleep(0.5)
    except KeyboardInterrupt:
        print("\nStopping Auto-Guard.")

if __name__ == "__main__":
    start_auto_monitor()

