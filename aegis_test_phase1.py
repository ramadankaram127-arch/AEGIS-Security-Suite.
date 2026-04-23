import time
import random
import base64

class AegisShield:
    def __init__(self):
        self.threshold = 2 # Max allowed requests per burst
        self.ip_monitor = {}
        self.blacklisted_ips = set() # Database for permanent blocking

    def encrypt_log(self, data):
        # Professional Base64 Obfuscation
        return base64.b64encode(data.encode()).decode()

    def analyze_traffic(self, ip_source):
        # Instant check against Blacklist database
        if ip_source in self.blacklisted_ips:
            return "PERMANENT_BLOCK"

        current_time = int(time.time())
        if ip_source not in self.ip_monitor:
            self.ip_monitor[ip_source] = {"count": 1, "last_seen": current_time}
        else:
            if current_time == self.ip_monitor[ip_source]["last_seen"]:
                self.ip_monitor[ip_source]["count"] += 1
            else:
                self.ip_monitor[ip_source]["count"] = 1
                self.ip_monitor[ip_source]["last_seen"] = current_time

        # Automatic Mitigation Logic
        if self.ip_monitor[ip_source]["count"] > self.threshold:
            self.blacklisted_ips.add(ip_source) 
            return "BLOCK"
        return "ALLOW"

def run_stress_test():
    shield = AegisShield()
    print("\n" + "="*65)
    print("      AEGIS CYBER-SECURITY - PHASE 1: PENETRATION TESTING")
    print("      SYSTEM STATUS: ACTIVE | MODE: AGGRESSIVE DEFENSE")
    print("="*65 + "\n")
    
    # Simulation Targets (Safe IPs vs One Malicious Actor)
    potential_sources = ["192.168.1.1", "10.0.0.5", "172.16.0.1", "66.66.66.66"]
    
    try:
        for i in range(1, 101): # 100 Packet Burst Simulation
            # The Attacker (66.66.66.66) floods the system
            if i % 3 == 0:
                source_ip = "66.66.66.66" 
            else:
                source_ip = random.choice(potential_sources[:-1])

            decision = shield.analyze_traffic(source_ip)
            encrypted_log = shield.encrypt_log(f"SRC:{source_ip}|DECISION:{decision}")

            if "BLOCK" in decision:
                print(f"[✘] PACKET {i:03} | SRC: {source_ip} | LOG: {encrypted_log}")
            else:
                print(f"[✔] PACKET {i:03} | SRC: {source_ip} | LOG: {encrypted_log}")
            
            time.sleep(0.05) # Realistic network speed simulation

        print("\n" + "="*65)
        print(f"      TEST SUMMARY | TOTAL THREATS NEUTRALIZED: {len(shield.blacklisted_ips)}")
        print(f"      BLACKLISTED ASSETS: {shield.blacklisted_ips}")
        print("="*65)

    except KeyboardInterrupt:
        print("\n[!] Emergency Shutdown Initiated.")

if __name__ == "__main__":
    run_stress_test()

