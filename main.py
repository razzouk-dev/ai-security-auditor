"""
main.py
-------
Entry point that ties the three pieces together:
  1. scanner.py       -> find open ports (Nmap)
  2. ai_advisor.py     -> reason about the findings (rule-based expert system)
  3. report_generator.py -> produce a readable Markdown report

Usage:
    python3 main.py
    (you will be asked for a target IP, or you can press Enter to
    run the demo with built-in sample data - no Nmap or network
    access required for the demo)
"""

from scanner import run_nmap_scan, parse_open_ports, load_sample_scan
from ai_advisor import analyze_findings, summarize
from report_generator import generate_report, save_report


def main():
    print("=== AI-Assisted Security Auditor (local, no API key needed) ===\n")
    target = input("Enter target IP (Enter = run demo with sample data): ").strip()

    if target:
        raw_output = run_nmap_scan(target)
        findings = parse_open_ports(raw_output)
        label = target
    else:
        print("[*] Running in demo mode with built-in sample findings.\n")
        findings = load_sample_scan()
        label = "192.168.1.50 (demo lab machine)"

    if not findings:
        print("[+] No open ports found. Nothing to report.")
        return

    analyzed = analyze_findings(findings)
    summary = summarize(analyzed)

    print(f"\n{summary}\n")
    for entry in analyzed:
        print(f"[{entry['risk'].upper()}] Port {entry['port']} ({entry['known_service']})")
        print(f"   Why: {entry['reason']}")
        print(f"   Fix: {entry['recommendation']}\n")

    report = generate_report(label, analyzed, summary)
    save_report(report)


if __name__ == "__main__":
    main()
