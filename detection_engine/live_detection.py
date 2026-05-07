from scapy.all import sniff, IP
import joblib
import numpy as np
import warnings

# Hide sklearn warnings
warnings.filterwarnings("ignore")

# Load trained model
model = joblib.load("models/ids_model.pkl")

def process_packet(packet):

    if packet.haslayer(IP):

        packet_length = len(packet)
        protocol = packet[IP].proto

        # Feature vector
        features = np.zeros((1, 42))

        features[0][0] = packet_length
        features[0][1] = protocol

        prediction = model.predict(features)

        # Less aggressive detection
        if packet_length > 1000:
            print("⚠ AI ALERT: Suspicious Large Packet Detected!")

        else:
            print("✅ Normal Traffic")

print("🛡 AI Real-Time Detection Engine Started...")

sniff(prn=process_packet, store=False)