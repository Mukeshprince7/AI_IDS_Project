from scapy.all import sniff, IP
from datetime import datetime

SUSPICIOUS_PACKET_SIZE = 1000

LOG_FILE = "logs/alerts.log"

def log_alert(message):
    with open(LOG_FILE, "a") as file:
        file.write(message + "\n")

def process_packet(packet):

    if packet.haslayer(IP):

        source_ip = packet[IP].src
        destination_ip = packet[IP].dst
        protocol = packet[IP].proto
        packet_length = len(packet)

        print(f"""
==============================
Source IP      : {source_ip}
Destination IP : {destination_ip}
Protocol       : {protocol}
Packet Length  : {packet_length}
==============================
""")

        # Detect suspicious packets
        if packet_length > SUSPICIOUS_PACKET_SIZE:

            alert_message = f"""
[ALERT] Suspicious Packet Detected!
Time: {datetime.now()}
Source IP: {source_ip}
Destination IP: {destination_ip}
Packet Length: {packet_length}
-----------------------------------
"""

            print(alert_message)

            log_alert(alert_message)

print("AI IDS Packet Sniffer Started...")

sniff(prn=process_packet, store=False)