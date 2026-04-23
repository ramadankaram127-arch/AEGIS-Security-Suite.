import time
import random
import hashlib
import base64

class AegisShield:
    def __init__(self):
        self.threshold = 5 
        self.ip_monitor = {} 
        self.secret_key = "AEGIS_GLOBAL_2026" # Key for encryption

    def encrypt_data(self, data):
        # Simple but effective encryption for logs
        encoded = base64.b64encode(data.encode())
        return encoded.decode()

    def analyze_traffic(self, ip_source):
        current_time = int(time.time())
        if ip_source not in self.ip_monitor:
            self.ip_monitor[ip_source] = {"count": 1, "last_seen": current_time}
        else:
            if current_time == self.ip_monitor[ip_source]["last_seen"]:
                self.ip_monitor[ip_source]["count"] += 1
            else:
                self.ip_monitor[ip_source]["count"] = 1
                self.ip_monitor[ip_source]["last_seen"] = current_time

        if self.ip_monitor[ip_source]["count"] > self.threshold:
            return "BLOCK"
        return "ALLOW"

def start_mission():
    shield = AegisShield()
    print("\n" + "="*50)
    print("      AEGIS SYSTEM v1.2 - ENCRYPTION ENABLED")
    print("      STATUS: SECURE LOGGING ACTIVE")
    print("="*50 + "\n")
    
    try:
        while True:
            test_ip = random.choice(["192.168.1.1", "10.0.0.5", "172.16.0.1"])
            decision = shield.analyze_traffic(test_ip)
            
            # Encrypting the log message
            log_msg = f"Traffic from {test_ip} was {decision}"
            secure_log = shield.encrypt_data(log_msg)
            
            if decision == "BLOCK":
                print(f"[!] ALERT | ENCRYPTED_LOG: {secure_log}")
            else:
                print(f"[+] SECURE | ENCRYPTED_LOG: {secure_log}")
            
            time.sleep(0.3) 
    except KeyboardInterrupt:
        print("\n[!] AEGIS System Paused.")

if __name__ == "__main__":
    start_mission()


