from scanner import scan_ports
from web_scanner import scan_web
from report import create_report

target = input("Enter authorized target: ")

ports = [21, 22, 25, 53, 80, 110, 135, 139, 443, 445, 3306, 8080]

print("\nScanning ports...\n")

port_results = scan_ports(target, ports)

for result in port_results:
    print(
        f"Port {result['port']} - "
        f"{result['status']} - "
        f"{result.get('service', '')}"
    )

print("\nChecking web security...\n")

web_results = scan_web(target)

for finding in web_results:
    print(
        f"[{finding['severity']}] "
        f"{finding['issue']}"
    )

report = create_report(
    target,
    port_results,
    web_results
)

print(f"\nReport generated: {report}")