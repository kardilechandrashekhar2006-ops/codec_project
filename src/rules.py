from scapy.all import *

# Example rule: block all traffic from a specific IP address
BLOCKED_IP = "192.168.1.100"

def check_packet(packet):
    """
    This function checks if a packet should be allowed or blocked.
    """
    if IP in packet and packet[IP].src == BLOCKED_IP:
        print(f"Blocking packet from {packet[IP].src}")
        return False
    return True
