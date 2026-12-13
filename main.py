
import os
import json
from datetime import datetime, timezone
from pathlib import Path

# MOHIT YOUTUBE AI AGENT
CHANNEL_NAME = "Mohit YouTube Channel"
TIMEZONE = "Asia/Kolkata"

def create_agent():
    print("=" * 45)
    print("MOHIT YOUTUBE AI AGENT")
    print("=" * 45)

    tasks = [
        "YouTube Trend Research",
        "Shorts Content Planning",
        "Long Video Content Planning",
        "Hindi Script Writing",
        "Powerful Hook Generation",
        "SEO Title and Description",
        "Hashtag Generation",
        "Thumbnail Planning",
        "YouTube Upload Preparation",
        "Weekly Performance Report"
    ]

    for task in tasks:
        print("[READY]", task)

    output = {
        "channel": CHANNEL_NAME,
        "timezone": TIMEZONE,
        "status": "Agent initialized",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "tasks": tasks,
        "publishing_approval_required": True
    }

    Path("output").mkdir(exist_ok=True)

    with open("output/agent_status.json", "w", encoding="utf-8") as file:
        json.dump(output, file, indent=4, ensure_ascii=False)

    print("\nAgent initialization successful!")
    print("Approval required before publishing.")

if __name__ == "__main__":
    create_agent()
