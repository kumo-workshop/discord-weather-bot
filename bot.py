import os
import datetime
import requests
import boto3
from dotenv import load_dotenv

load_dotenv()

WEBHOOK = os.environ.get("DISCORD_WEBHOOK_URL", "")
BUCKET = os.environ.get("S3_BUCKET", "weather-bot-logs")
LAT, LON = 35.68, 139.76  # Tokyo


def get_weather():
    r = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={"latitude": LAT, "longitude": LON,
                "daily": "temperature_2m_max,temperature_2m_min",
                "timezone": "Asia/Tokyo"},
        timeout=10,
    )
    r.raise_for_status()
    d = r.json()["daily"]
    return f"今日の東京: 最高 {d['temperature_2m_max'][0]}℃ / 最低 {d['temperature_2m_min'][0]}℃"


def save_log(text):
    s3 = boto3.client("s3")
    key = f"logs/{datetime.date.today()}.txt"
    s3.put_object(Bucket=BUCKET, Key=key, Body=text.encode())


def main():
    msg = get_weather()
    if WEBHOOK:
        requests.post(WEBHOOK, json={"content": msg}, timeout=10)
    save_log(msg)
    print(msg)


if __name__ == "__main__":
    main()
