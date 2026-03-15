import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scapy.all import *
from src.rules import check_packet
from src.logger import log_packet

def process_packet(packet):
    """
    This function is called for each packet sniffed by the firewall.
    """
    if check_packet(packet):
        log_packet(packet)
        print(f"Allowing packet: {packet.summary()}")
    else:
        print(f"Blocking packet: {packet.summary()}")

def main():
    """
    Main function to start the firewall.
    """
    if len(sys.argv) > 1:
        # Sniff packets from a specific interface
        sniff(iface=sys.argv[1], prn=process_packet)
    else:
        # Sniff packets from all interfaces
        sniff(prn=process_packet)

if __name__ == "__main__":
    main()
