import socket

COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    8080: "HTTP-alt",
}

MAX_PORTS_PER_SCAN = 1024

def port_service(port):
    return COMMON_PORTS.get(port, "Unknown")

def valid_range(start, end):
    if start < 1 or end > 65535:
        return False
    if start > end:
        return False
    if end - start + 1 > MAX_PORTS_PER_SCAN:
        return False
    return True

def resolve_host(name):
    try:
        return socket.gethostbyname(name)
    except (socket.gaierror, UnicodeError):
        return None

def is_port_open(host, port, timeout=0.5):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            return s.connect_ex((host, port)) == 0
    except OSError:
        return False

def scan_ports(host, start, end, timeout=0.5):
    open_ports = []
    for port in range(start, end + 1):
        if is_port_open(host, port, timeout):
            open_ports.append(port)
    return open_ports

def check_website(name):
    ip = resolve_host(name)
    if ip is None:
        return None
    return {
        "ip": ip,
        "http_open": is_port_open(ip, 80, 2),
        "https_open": is_port_open(ip, 443, 2),
    }

def describe(is_open):
    if is_open:
        return "open"
    return "closed"

def get_port(prompt):
    while True:
        text = input(prompt)
        if text.isdigit():
            return int(text)
        print("Enter a whole number.")

def main():
    print("Network Checker")
    print("Only scan your own computer or networks you have permission to test.")

    while True:
        print("")
        print("1. Check a website (DNS lookup, then ports 80 and 443)")
        print("2. Scan a port range on a host")
        print("3. Quit")
        choice = input("Choose 1, 2 or 3: ")

        if choice == "1":
            name = input("Website name (for example google.com): ").strip()
            result = check_website(name)
            if result is None:
                print("Could not find that host. Check the spelling and your internet connection.")
            else:
                print("IP address: " + result["ip"])
                print("Port 80 (HTTP): " + describe(result["http_open"]))
                print("Port 443 (HTTPS): " + describe(result["https_open"]))
        elif choice == "2":
            host = input("Host to scan (press Enter for 127.0.0.1): ").strip()
            if host == "":
                host = "127.0.0.1"
            ip = resolve_host(host)
            if ip is None:
                print("Could not find that host.")
                continue
            start = get_port("First port: ")
            end = get_port("Last port: ")
            if not valid_range(start, end):
                print("Use ports 1 to 65535, first before last, with at most "
                      + str(MAX_PORTS_PER_SCAN) + " ports per scan.")
                continue
            print("Scanning " + ip + " ports " + str(start) + " to " + str(end) + "...")
            open_ports = scan_ports(ip, start, end)
            if len(open_ports) == 0:
                print("No open ports found in that range.")
            else:
                for port in open_ports:
                    print("Port " + str(port) + " is open (" + port_service(port) + ")")
        elif choice == "3":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()