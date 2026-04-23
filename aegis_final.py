import time
import base64
import hashlib

class AegisFinalSystem:
    def __init__(self):
        self.device_id = "AEGIS_UNIT_001"
        self.cloud_key = "SECURE_CLOUD_LINK"

    def generate_secure_report(self, threat_type, source):
        timestamp = time.ctime()
        # Create a digital signature for authenticity
        raw_report = f"{timestamp} | {self.device_id} | THREAT: {threat_type} | SRC: {source}"
        signature = hashlib.sha256((raw_report + self.cloud_key).encode()).hexdigest()[:10]
        
        # Encrypt the whole thing for the cloud
        encrypted_packet = base64.b64encode(f"{raw_report} | SIG: {signature}".encode()).decode()
        return encrypted_packet

def start_final_mission():
    aegis = AegisFinalSystem()
    print("\n" + "="*60)
    print("      AEGIS PHASE 3: REMOTE COMMAND & CONTROL")
    print("      STATUS: PREPARING SECURE CLOUD UPLOAD...")
    print("="*60 + "\n")

    # Scenario: Threat detected in the car, sending report to owner
    threats = [("SPEED_SPOOFING", "CAN_BUS_ID_0x1A"), ("DOOR_HACK", "REMOTE_RF_SIGNAL")]

    for threat, src in threats:
        print(f"[!] Threat Detected: {threat}")
        print("[+] Encrypting report for Remote Server...")
        secure_packet = aegis.generate_secure_report(threat, src)
        time.sleep(1)
        print(f"[✔] SECURE PACKET READY FOR TRANSMISSION:")
        print(f">>> {secure_packet}\n")
        time.sleep(0.5)

if __name__ == "__main__":
    start_final_mission()

