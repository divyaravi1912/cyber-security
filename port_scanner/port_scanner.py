import socket



def scan_port(ip, port):
    try:
        sock = socket.socket()
        sock.settimeout(0.5)
        sock.connect((ip, port))
        print(f"✅ Port {port} is OPEN")
        sock.close()
        
        grab_banner(ip, port)
    except:
        pass

def grab_banner(ip, port):
    try:
        sock = socket.socket()
        sock.settimeout(1)
        sock.connect((ip, port))
        banner = sock.recv(1024).decode().strip()
        print(f"🛡️ Banner on port {port}: {banner}")
        sock.close()
    except:
        pass

def main():
    target = input("Enter IP address or website: ")
    print(f"\nScanning {target}...\n")
    for port in range(1, 1025):  # Scanning ports 1 to 1024
        scan_port(target, port)

if __name__ == "__main__":
    main()
