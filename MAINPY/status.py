import os
import re
import subprocess
from datetime import datetime, timezone

REPO = "YoVip123/EPG"
BRANCH = "main"

PROVIDERS = [
    ("All-In-One (Combined)", "allinone.xml.gz"),
    ("Airtel", "Airtelepg.xml.gz"),
    ("Dish TV", "dishtvEPG.xml.gz"),
    ("GTPL", "GTPL.xml.gz"),
    ("JioTV", "jio.xml.gz"),
    ("Sun NXT", "sunnxt.xml.gz"),
    ("Tata Play", "tata.xml.gz"),
    ("Tata Play (7-Day V2)", "tata7dayV2.xml.gz"),
    ("ZEE5", "Zee5.xml.gz"),
    ("PIONEER DIGITAL TV", "PioneerTv.xml.gz"),
    ("EKTV", "EKTVEpg.xml.gz"),
]

def format_size(size_bytes):
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.0f} KB"
    else:
        return f"{size_bytes / (1024 * 1024):.1f} MB"

def get_last_commit_time(filepath):
    try:
        output = subprocess.check_output(
            ["git", "log", "-1", "--format=%ct", "--", filepath],
            stderr=subprocess.DEVNULL
        ).decode("utf-8").strip()
        if output:
            return int(output)
    except Exception:
        pass
    return None

def format_time_ago(timestamp, now_ts):
    if not timestamp:
        return "Unknown", "🔴"
    diff = max(0, int(now_ts - timestamp))
    hours = diff / 3600
    status = "🟢" if hours <= 24 else "🔴"

    if diff < 60:
        ago = f"{diff}s ago"
    elif diff < 3600:
        ago = f"{diff // 60}m ago"
    elif diff < 86400:
        ago = f"{diff // 3600}h ago"
    else:
        ago = f"{diff // 86400}d ago"
    return ago, status

def build_table():
    now = datetime.now(timezone.utc)
    now_ts = now.timestamp()

    lines = [
        "| Provider | Last Updated | Size (GZ) | Status | XML.GZ |",
        "|----------|--------------|-----------|:------:|--------|"
    ]

    for name, filename in PROVIDERS:
        if os.path.exists(filename):
            size_str = format_size(os.path.getsize(filename))
            commit_ts = get_last_commit_time(filename)
            ago_str, status_icon = format_time_ago(commit_ts, now_ts)
        else:
            size_str = "Missing"
            ago_str = "N/A"
            status_icon = "🔴"

        raw_url = f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/{filename}"
        lines.append(
            f"| **{name}** | {ago_str} | {size_str} | {status_icon} | [GZ]({raw_url}) |"
        )

    lines.append("")
    lines.append(f"_Status last checked: {now.strftime('%Y-%m-%d %H:%M UTC')}_")
    return "\n".join(lines)

def main():
    with open("README.md", "r", encoding="utf-8") as f:
        content = f.read()

    new_table = build_table()
    replacement = f"<!-- EPG_STATUS_START -->\n{new_table}\n<!-- EPG_STATUS_END -->"

    updated_content = re.sub(
        r"<!-- EPG_STATUS_START -->.*?<!-- EPG_STATUS_END -->",
        replacement,
        content,
        flags=re.DOTALL
    )

    if updated_content != content:
        with open("README.md", "w", encoding="utf-8") as f:
            f.write(updated_content)
        print("README.md updated successfully.")
    else:
        print("No changes detected.")

if __name__ == "__main__":
    main()
