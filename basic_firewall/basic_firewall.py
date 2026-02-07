from scapy.all import sniff, IP, TCP

# Define blocked IPs and ports
blocked_ips = ["192.168.1.100"]   # Example IP
blocked_ports = [22, 23]          # Example ports (SSH, Telnet)

def packet_filter(packet):
    if packet.haslayer(IP):
        ip_src = packet[IP].src
        if ip_src in blocked_ips:
            print(f"🚫 Blocked packet from {ip_src}")
            return

    if packet.haslayer(TCP):
        port = packet[TCP].dport
        if port in blocked_ports:
            print(f"🚫 Blocked TCP packet to port {port}")
            return

    # Otherwise allow
    print(f"✅ Allowed packet: {packet.summary()}")

def main():
    print("🛡️ Simple Firewall Started... (Press Ctrl+C to stop)")
    sniff(prn=packet_filter, store=0)

if __name__ == "__main__":
    main()
