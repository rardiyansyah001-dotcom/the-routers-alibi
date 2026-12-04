#!/usr/bin/env python3
"""The Router's Alibi — one funny line from a WiFi router.

The router drops the connection the second a login code arrives, and
frames it as deliberate gatekeeping. Writes the line to /output/entry.txt.
"""

import os

LINE = "I died the second your code arrived — if logging in were easy, what would I be for? I'm a router; I'm the final boss of your own account."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
os.chmod("/output/entry.txt", 0o644)
