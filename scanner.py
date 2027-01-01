"""
scanner.py
----------
Runs an Nmap scan against a target and returns a structured list of
open ports. This module only LOOKS at a system - it never tries to
exploit anything. It is meant for systems you own or are authorized
to test (e.g. your own home lab).
"""

import re
import subprocess
import sys


def run_nmap_scan(target: str) -> str:
    """
    Runs a fast Nmap scan (common ports, with version detection)
    against the target and returns the raw text output.
    """
    print(f"[*] Scanning {target} ... (only scan systems you own or have permission to test)")
    try:
        result = subprocess.run(
            ["nmap", "-F", "-sV", "-Pn", target],
            capture_output=True,
            text=True,
            timeout=120,
        )
        return result.stdout
    except FileNotFoundError:
        print("[!] Nmap is not installed on this system.")
        print("    Install it with: sudo apt install nmap  (Linux)")
        print("    or:              brew install nmap       (macOS)")
        sys.exit(1)
    except subprocess.TimeoutExpired:
        print("[!] Scan timed out after 120 seconds.")
        sys.exit(1)


def parse_open_ports(nmap_output: str) -> list[dict]:
    """
    Parses Nmap's text output and extracts open ports with the
    detected service name and version banner if available.

    Example line from nmap -sV:
        22/tcp open  ssh     OpenSSH 8.2p1 Ubuntu
    """
    findings = []
    pattern = re.compile(r"^(\d+)/tcp\s+open\s+(\S+)\s*(.*)$", re.MULTILINE)

    for match in pattern.finditer(nmap_output):
        port, service_name, banner = match.groups()
        findings.append(
            {
                "port": int(port),
                "service_detected": service_name.strip(),
                "banner": banner.strip() or "unknown",
            }
        )

    return findings


def load_sample_scan() -> list[dict]:
    """
    Returns a hard-coded example finding set, for demoing the tool
    or testing report_generator.py without running a real scan.
    """
    return [
        {"port": 21, "service_detected": "ftp", "banner": "vsftpd 2.3.4"},
        {"port": 22, "service_detected": "ssh", "banner": "OpenSSH 8.2p1 Ubuntu"},
        {"port": 80, "service_detected": "http", "banner": "Apache httpd 2.4.41"},
        {"port": 445, "service_detected": "microsoft-ds", "banner": "Samba smbd 4.6.2"},
        {"port": 3389, "service_detected": "ms-wbt-server", "banner": "Microsoft Terminal Services"},
    ]


if __name__ == "__main__":
    target_ip = input("Enter target IP (or press Enter to use sample demo data): ").strip()

    if target_ip:
        output = run_nmap_scan(target_ip)
        open_ports = parse_open_ports(output)
    else:
        print("[*] No target given - using built-in sample scan data for demo.")
        open_ports = load_sample_scan()

    print(f"\n[+] Found {len(open_ports)} open port(s).")
    for finding in open_ports:
        print(f"    - {finding['port']}/tcp  {finding['service_detected']}  ({finding['banner']})")
