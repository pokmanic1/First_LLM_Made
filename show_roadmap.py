"""Afișează ROADMAP.md colorat în terminal: verde = DONE, galben = DOING, gri = TODO.

Rulare:  python show_roadmap.py
"""
import re
import sys
from pathlib import Path

GREEN, YELLOW, GRAY, BOLD, RESET = "\033[92m", "\033[93m", "\033[90m", "\033[1m", "\033[0m"
STYLE = {
    "DONE": (GREEN, "🟢 DONE "),
    "DOING": (YELLOW, "🟡 DOING"),
    "TODO": (GRAY, "⚪ TODO "),
}

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

text = Path(__file__).with_name("ROADMAP.md").read_text(encoding="utf-8")

# Împarte pe secțiuni "## PASUL n — titlu" / "## BONUS ..."
sections = re.split(r"(?m)^## (?=PASUL|BONUS)", text)[1:]

done_total = checks_total = 0
rows = []
for sec in sections:
    title = sec.splitlines()[0].strip()
    m = re.search(r"STATUS:\s*(DONE|DOING|TODO)", sec)
    status = m.group(1) if m else "TODO"
    done = len(re.findall(r"- \[x\]", sec))
    total = done + len(re.findall(r"- \[ \]", sec))
    done_total += done
    checks_total += total
    rows.append((title, status, done, total))

print(f"\n{BOLD}ROADMAP — GPT de la zero{RESET}\n")
for title, status, done, total in rows:
    color, label = STYLE[status]
    bar_len = 20
    filled = round(bar_len * done / total) if total else 0
    bar = "█" * filled + "░" * (bar_len - filled)
    print(f"{color}{label}  {title:<48} {bar} {done}/{total}{RESET}")

pct = round(100 * done_total / checks_total) if checks_total else 0
print(f"\n{BOLD}Total: {done_total}/{checks_total} sarcini ({pct}%){RESET}")

nxt = next((r for r in rows if r[1] in ("DOING", "TODO")), None)
if nxt:
    print(f"{YELLOW}Urmează: {nxt[0]}{RESET}\n")
