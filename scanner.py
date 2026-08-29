import socket

def scan_ports(target, ports):
    results = []

    try:
        ip = socket.gethostbyname(target)
    except socket.gaierror:
        return [{"port": 0, "status": "Invalid host"}]

    for port in ports:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)

        try:
            result = sock.connect_ex((ip, port))

            if result == 0:
                try:
                    service = socket.getservbyport(port)
                except:
                    service = "Unknown"

                results.append({
                    "port": port,
                    "status": "Open",
                    "service": service
                })

        finally:
            sock.close()

    return results