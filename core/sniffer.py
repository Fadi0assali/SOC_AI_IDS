from scapy.all import sniff, IP
from core.features import extract_features
from core.engine import predict
from core.logger import log

def process(packet):
    try:
        features, meta = extract_features(packet)

        if features is None:
            return

        pred, prob, risk = predict(features)

        log(meta, pred, risk)

    except Exception as e:
        print("Error:", e)

print(" IDS RUNNING LIVE...")

try:
    sniff(prn=process, store=0, count=0)
except PermissionError:
    print("Live sniffing requires elevated permissions or a compatible packet-capture environment.")