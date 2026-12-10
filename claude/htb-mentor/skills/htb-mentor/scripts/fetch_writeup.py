#!/usr/bin/env python3
"""
Find HackTheBox writeups across multiple reputable sources.

This script does not fetch content itself; it prints an ordered list of
search queries for Claude to run with the web_search tool. 0xdf.gitlab.io
is tried first (consistently deep, methodical writeups), followed by other
well-known HTB writeup sources, with a generic open search as the final
fallback. The mentor should try sources in order and stop as soon as one
yields a usable writeup - it does not need to exhaust the whole list.
"""

import sys


def main():
    if len(sys.argv) < 2:
        print("Usage: fetch_writeup.py <box-name>", file=sys.stderr)
        sys.exit(1)

    box_name = sys.argv[1].strip()

    # Return search guidance for Claude to use web_search tool.
    # Ordered by typical writeup quality/completeness, not exclusivity -
    # treat PRIMARY as the preferred starting point, not the only source.
    print("SEARCH_REQUIRED")
    print(f"PRIMARY: site:0xdf.gitlab.io {box_name} HackTheBox")
    print(f"SECONDARY_1: site:ippsec.rocks {box_name}")
    print(f"SECONDARY_2: site:infosecwriteups.com {box_name} HackTheBox")
    print(f"SECONDARY_3: site:hackingarticles.in {box_name} HackTheBox walkthrough")
    print(f"SECONDARY_4: site:medium.com {box_name} HackTheBox writeup")
    print(f"SECONDARY_5: site:github.com {box_name} HackTheBox writeup")
    print(f"FALLBACK: {box_name} HackTheBox writeup")


if __name__ == "__main__":
    main()
