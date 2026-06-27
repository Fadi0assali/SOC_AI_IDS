import numpy as np
from scapy.all import IP, TCP, UDP

def extract_features(packet):


    if IP not in packet:
        return None, None

    ip = packet[IP]

    
    meta = {
        "src": ip.src,
        "dst": ip.dst
    }

   
    duration = 1  
    src_bytes = len(packet[IP].payload)
    dst_bytes = len(packet)
    packet_length = len(packet)

    
    if TCP in packet:
        protocol = 0   # TCP
    elif UDP in packet:
        protocol = 1   # UDP
    else:
        protocol = 2   # Other

    
    features = np.array([[
        duration,
        src_bytes,
        dst_bytes,
        packet_length,
        protocol
    ]])

    return features, meta