# 🛡️ AI Security Auditor

**Turns a raw network scan into a prioritized, plain-language security report — fully local, no API key, no cost.**

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Nmap](https://img.shields.io/badge/Nmap-powered-brightgreen?logo=nmap&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-lightgrey)
![No API key](https://img.shields.io/badge/API%20key-not%20required-success)

---

## 🎯 The problem

A raw Nmap scan gives you a wall of ports and service banners. It tells you *what* is open — not *whether it matters*, *why it's dangerous*, or *what to fix first*. For a beginner (or a busy admin), that gap is where real vulnerabilities get missed.

## 💡 What this tool does

**AI Security Auditor** closes that gap with a three-stage pipeline:

```
 ┌──────────────┐      ┌───────────────────┐      ┌──────────────────────┐
 │  scanner.py   │ ───▶ │   ai_advisor.py    │ ───▶ │  report_generator.py  │
 │  Nmap scan +  │      │  Rule-based AI     │      │  Clean Markdown       │
 │  parsing      │      │  expert system     │      │  report               │
 └──────────────┘      └───────────────────┘      └──────────────────────┘
      finds                reasons about              explains the result
   open ports            risk & priority              to a human reader
```

1. **Scan** — Nmap finds every open port and fingerprints the running service.
2. **Reason** — a local knowledge base (`rules/port_rules.json`) scores each finding (`critical → info`), explains *why* it's a risk, and sorts everything by urgency. This is a classic **rule-based expert system**: encoded expert knowledge + an inference step — a foundational branch of AI that predates LLMs and needs no external API.
3. **Report** — the findings become a clean, readable Markdown report, ready to hand to a manager or attach to a ticket.

## 📋 Example output

> Full example: [`examples/sample_report.md`](examples/sample_report.md)

| Risk | Port | Service | Finding |
|:---:|:---:|---|---|
| 🔴 CRITICAL | 3389 | RDP | One of the most common ransomware entry points |
| 🔴 CRITICAL | 445 | SMB | Historically exploited by major worms (WannaCry, NotPetya) |
| 🟠 HIGH | 21 | FTP | Sends credentials in plain text |
| 🟡 MEDIUM | 80 | HTTP | Unencrypted traffic |

Each row comes with a **one-line fix recommendation** in the full report — no further research needed to act on it.

## 🚀 Quick start

```bash
git clone https://github.com/razzouk-dev/ai-security-auditor.git
cd ai-security-auditor

# Demo mode — no Nmap, no network, no setup. Just press Enter.
python3 main.py
```

To audit a real machine in your own lab:

```bash
sudo apt install nmap          # if not already installed
python3 main.py
# → enter your lab machine's IP, e.g. 192.168.1.50
```

> ⚠️ **Only scan systems you own or have explicit permission to test.** This tool scans and reports — it never attempts to exploit anything.

## 🧠 Why a rule-based system, not an LLM?

This project is a deliberate choice: build the reasoning layer from first principles before reaching for an API.

- **Free and reproducible** — runs anywhere, no billing, no rate limits, no internet dependency for the reasoning step.
- **Transparent** — every verdict traces back to a readable rule, not a black-box prompt.
- **A real foundation** — expert systems are how "AI" meant *encoded decision logic* long before LLMs, and understanding that makes the LLM layer (see below) a genuine upgrade, not magic.

## 🗂️ Project structure

```
ai-security-auditor/
├── main.py                  # entry point — ties the pipeline together
├── scanner.py                # Nmap scan + output parsing
├── ai_advisor.py              # rule-based expert system (risk scoring + reasoning)
├── report_generator.py        # Markdown report builder
├── rules/
│   └── port_rules.json        # knowledge base: risky ports, why, and the fix
├── examples/
│   └── sample_report.md       # a full generated report, ready to view
└── requirements.txt
```

## 🛣️ Roadmap

- [ ] Swap the rule engine for a real LLM call (Claude/OpenAI) in `ai_advisor.py` for free-text reasoning
- [ ] CVE lookups via the NVD API for version-specific findings
- [ ] PDF export
- [ ] Minimal Flask web UI for uploading/viewing reports

## 👤 About this project

Built as a hands-on learning project while studying for CompTIA A+ / Network+, to explore defensive security tooling and where AI techniques genuinely add value — as opposed to offensive automation, which gets most of the attention. Everything here is scan-and-report only; nothing in this repo attempts to exploit a target.

## ⚖️ Disclaimer

For educational use on systems you own or are authorized to test. Scanning systems without permission may be illegal. The author takes no responsibility for misuse.
