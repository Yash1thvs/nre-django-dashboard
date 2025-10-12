import requests
from collections import defaultdict
import datetime

# ---------------------------
# Fetch devices from Flask API
# ---------------------------
def fetch_devices_from_flask(api_url):
    """Fetch devices list from Flask API."""
    try:
        response = requests.get(api_url, timeout=5)
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Flask API returned {response.status_code}")
            return []
    except Exception as e:
        print(f"Error fetching devices: {e}")
        return []


# ---------------------------
# Aggregate counts for cards and line chart
# ---------------------------
def aggregate_device_stats(devices):
    """Calculate up/down/total counts and daily chart data."""
    up_count = len([d for d in devices if d.get("status") == "Up"])
    down_count = len([d for d in devices if d.get("status") == "Down"])
    total_count = len(devices)

    # Line chart aggregation
    daily_status = defaultdict(lambda: {"Up": 0, "Down": 0})
    for d in devices:
        date_key = d.get("date")
        if not date_key:
            continue
        daily_status[date_key][d["status"]] += 1

    sorted_data = sorted(daily_status.items(), key=lambda x: x[0])
    days = [
        datetime.datetime.strptime(date, "%Y-%m-%d").strftime("%A")
        for date, _ in sorted_data
    ]
    up_counts = [v["Up"] for _, v in sorted_data]
    down_counts = [v["Down"] for _, v in sorted_data]

    return {
        "up_count": up_count,
        "down_count": down_count,
        "total_count": total_count,
        "days": days,
        "up_counts": up_counts,
        "down_counts": down_counts,
    }