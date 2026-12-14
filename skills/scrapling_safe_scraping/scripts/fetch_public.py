#!/usr/bin/env python3
"""Fetch one public page politely and extract title, text and links.

Standard library only. Checks robots.txt, refuses private or local hosts,
sends no cookies or credentials, caps response size, and does not attempt
to bypass any access control.
"""
import argparse, html.parser, ipaddress, json, socket, sys, urllib.parse, urllib.request, urllib.robotparser

UA = "MuseSafeFetcher/1.0 (+public page collection requested by the account owner)"

class Extractor(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.title, self._in_title, self._skip = "", False, 0
        self.text, self.links = [], []
    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript"):
            self._skip += 1
        if tag == "title":
            self._in_title = True
        if tag == "a":
            href = dict(attrs).get("href")
            if href:
                self.links.append(href)
    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript") and self._skip:
            self._skip -= 1
        if tag == "title":
            self._in_title = False
    def handle_data(self, data):
        chunk = " ".join(data.split())
        if not chunk or self._skip:
            return
        if self._in_title:
            self.title += chunk
        else:
            self.text.append(chunk)

def refuse_private_host(host: str) -> None:
    if host in ("localhost",) or host.endswith(".local"):
        raise SystemExit(f"Refused local host: {host}")
    fake_ip_range = ipaddress.ip_network("198.18.0.0/15")  # this VM resolves public hosts into this range
    for info in socket.getaddrinfo(host, None):
        ip = ipaddress.ip_address(info[4][0])
        if ip in fake_ip_range:
            continue
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved:
            raise SystemExit(f"Refused non-public address for {host}: {ip}")

def main() -> int:
    ap = argparse.ArgumentParser(description="Fetch one public page after a robots.txt check.")
    ap.add_argument("url", help="Public http(s) URL to fetch")
    ap.add_argument("--max-links", type=int, default=50)
    ap.add_argument("--max-text-chars", type=int, default=20000)
    ap.add_argument("--timeout", type=float, default=15.0)
    args = ap.parse_args()
    parsed = urllib.parse.urlparse(args.url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        raise SystemExit("Only public http(s) URLs are allowed.")
    if parsed.username or parsed.password:
        raise SystemExit("URLs with embedded credentials are refused.")
    refuse_private_host(parsed.hostname)
    robots = urllib.robotparser.RobotFileParser()
    robots.set_url(urllib.parse.urljoin(args.url, "/robots.txt"))
    try:
        robots.read()
        if not robots.can_fetch(UA, args.url):
            raise SystemExit("robots.txt disallows fetching this URL. Stopping.")
    except SystemExit:
        raise
    except Exception:
        pass  # No readable robots.txt means no stated restriction; terms still apply.
    request = urllib.request.Request(args.url, headers={"User-Agent": UA, "Accept": "text/html"})
    with urllib.request.urlopen(request, timeout=args.timeout) as response:
        body = response.read(2_000_000)
        charset = response.headers.get_content_charset() or "utf-8"
        status, final_url = response.status, response.geturl()
    parser = Extractor()
    parser.feed(body.decode(charset, errors="replace"))
    links = [urllib.parse.urljoin(final_url, link) for link in parser.links]
    print(json.dumps({
        "url": final_url, "status": status, "title": parser.title,
        "text": "\n".join(parser.text)[: args.max_text_chars],
        "links": links[: args.max_links],
    }, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    sys.exit(main())
