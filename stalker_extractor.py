
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import json
import requests
from pathlib import Path

API_URL = os.getenv("IPTV_API_URL", "")
API_TOKEN = os.getenv("IPTV_API_TOKEN", "")

OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

M3U_FILE = OUTPUT_DIR / "playlist.m3u"
JSON_FILE = OUTPUT_DIR / "channels.json"


def get_channels():

    if not API_URL:
        raise ValueError("IPTV_API_URL is not configured")

    headers = {
        "Accept": "application/json"
    }

    if API_TOKEN:
        headers["Authorization"] = f"Bearer {API_TOKEN}"

    response = requests.get(
        API_URL,
        headers=headers,
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    if isinstance(data, dict):
        channels = data.get("channels", [])
    elif isinstance(data, list):
        channels = data
    else:
        raise ValueError("Invalid API response")

    return channels


def create_playlist(channels):

    valid_channels = []

    for channel in channels:

        name = str(channel.get("name", "")).strip()
        url = str(channel.get("url", "")).strip()

        if not name or not url:
            continue

        if not url.startswith(("http://", "https://")):
            continue

        valid_channels.append({
            "name": name,
            "url": url,
            "logo": channel.get("logo", ""),
            "group": channel.get("group", "Live TV")
        })

    with open(M3U_FILE, "w", encoding="utf-8") as file:

        file.write("#EXTM3U\n")

        for channel in valid_channels:

            name = channel["name"]
            url = channel["url"]
            logo = channel["logo"]
            group = channel["group"]

            file.write(
                f'#EXTINF:-1 tvg-logo="{logo}" '
                f'group-title="{group}",{name}\n'
            )

            file.write(url + "\n")

    with open(JSON_FILE, "w", encoding="utf-8") as file:
        json.dump(
            valid_channels,
            file,
            indent=2,
            ensure_ascii=False
        )

    return len(valid_channels)


def main():

    print("Starting IPTV Playlist Exporter...")

    channels = get_channels()

    total = create_playlist(channels)

    print(f"Total exported channels: {total}")
    print(f"Playlist: {M3U_FILE}")
    print(f"JSON: {JSON_FILE}")


if __name__ == "__main__":
    main()
