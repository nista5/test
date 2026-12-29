
import requests
import json
import re
import time
from urllib.parse import quote

PORTAL = "http://line.tivi-one.net/"
MAC = "00:1A:79:1D:12:35"

BASE = PORTAL.rstrip("/") + "/server/load.php"

session = requests.Session()

session.headers.update({
    "User-Agent": "Mozilla/5.0",
    "Referer": PORTAL,
    "Accept": "*/*",
    "Cookie": f"mac={MAC}; stb_lang=en; timezone=Asia/Dhaka"
})

def api(action, **params):
    data = {
        "type": "stb",
        "action": action,
        "JsHttpRequest": "1-xml"
    }
    data.update(params)

    response = session.get(BASE, params=data, timeout=20)
    response.raise_for_status()
    return response.json()

def main():
    print("[*] Checking portal connection...")

    try:
        response = session.get(PORTAL, timeout=20)
        print("[+] Portal reachable:", response.status_code)
    except Exception as e:
        print("[-] Connection error:", e)
        return

    print("[*] This portal may require authorized authentication.")
    print("[*] A MAC address alone does not provide access.")

    print("[+] Connection check completed.")

if __name__ == "__main__":
    main()
