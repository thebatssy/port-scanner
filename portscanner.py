import socket
import argparse
import time
import threading
from concurrent.futures import ThreadPoolExecutor
from colorama import Fore, init
from services import COMMON_SERVICES

init(autoreset=True)

print_lock = threading.Lock()

def parse_args():
    parser = argparse.ArgumentParser(description="Multithreaded Port Scanner")

    parser.add_argument("--target", required=True, help="Target IP or domain")
    parser.add_argument("--ports", default="1-1000", help="Port range (example 1-1000)")
    parser.add_argument("--threads", type=int, default=100, help="Number of threads")
    
    return parser.parse_args()


def resolve_target(target):
    try:
        return socket.gethostbyname(target)
    except socket.gaierror:
        print(Fore.RED + "Host resolution failed")
        exit()


def parse_ports(port_range):
    start, end = port_range.split("-")
    return range(int(start), int(end)+1)


def detect_service(port):
    return COMMON_SERVICES.get(port, "Unknown")


def parse_http_banner(banner):
    lines = banner.split("\r\n")

    for line in lines:
        if "Server:" in line:
            return line

    return banner.split("\n")[0]


def grab_banner(sock, port, target):
    try:
        if port in [80, 8080, 8000, 443]:

            request = f"HEAD / HTTP/1.1\r\nHost: {target}\r\n\r\n"
            sock.send(request.encode())

            data = sock.recv(1024).decode(errors="ignore")

            return parse_http_banner(data)

        else:

            data = sock.recv(1024)

            return data.decode(errors="ignore").strip()

    except:
        return ""


def scan_port(target, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)

    try:
        result = sock.connect_ex((target, port))

        if result == 0:
            service = detect_service(port)
            banner = grab_banner(sock, port, target)
            with print_lock:
                print(
                    f"{Fore.GREEN}{port:<8}"
                    f"{Fore.GREEN}{'OPEN':<10}"
                    f"{Fore.YELLOW}{service:<12}"
                    f"{Fore.WHITE}{banner}"
                )

    finally:
        sock.close()


def run_scan(target, ports, threads):
    with ThreadPoolExecutor(max_workers=threads) as executor:
        for port in ports:
            executor.submit(scan_port, target, port)


def main():
    args = parse_args()

    target_ip = resolve_target(args.target)

    ports = parse_ports(args.ports)

    start = time.time()

    print(Fore.MAGENTA + "\n==============================")
    print(Fore.MAGENTA + "  MULTITHREADED PORT SCANNER")
    print(Fore.MAGENTA + "==============================\n")

    print(Fore.CYAN + f"Target : {args.target}")
    print(Fore.CYAN + f"IP     : {target_ip}")
    print(Fore.CYAN + f"Threads: {args.threads}\n")

    print("PORT    STATE     SERVICE     BANNER")
    print("-" * 60)

    run_scan(target_ip, ports, args.threads)

    end = time.time()

    print(Fore.CYAN + f"\nScan completed in {round(end-start,2)} seconds\n")

if __name__ == "__main__":
    main()