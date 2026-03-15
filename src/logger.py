import datetime

LOG_FILE = "firewall.log"

def log_packet(packet):
    """
    Logs information about a packet to a file.
    """
    with open(LOG_FILE, "a") as f:
        f.write(f"[{datetime.datetime.now()}] {packet.summary()}\n")
