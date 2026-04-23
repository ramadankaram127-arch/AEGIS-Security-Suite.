import os
import datetime
import csv

def scan_and_log():
    network_prefix = "192.168.1." 
    filename = "network_report.csv"
    
    if not os.path.exists(filename):
        with open(filename, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["Timestamp", "IP_Address", "Status"])

    print(f"[*] Aegis Intelligence Gathering Started...")
    
    with open(filename, 'a', newline='') as f:
        writer = csv.writer(f)
        for i in range(1, 11): 
            ip = network_prefix + str(i)
            response = os.system(f"ping -c 1 -W 1 {ip} > /dev/null 2>&1")
            time_now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            if response == 0:
                print(f"[+] Device Spotted: {ip}")
                writer.writerow([time_now, ip, "Online"])
            else:
                writer.writerow([time_now, ip, "Offline"])

    print(f"\n[✔] Data saved to {filename}")

if __name__ == "__main__":
    scan_and_log()

