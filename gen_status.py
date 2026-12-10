#!/usr/bin/env python3
"""Render a bilingual VPN status page with atomic file replacement."""
import argparse
import json
import os


def render_containers(items):
    rows = []
    for c in items:
        cls = "up" if str(c.get("status", "")).upper() in ("UP", "ONLINE", "RUNNING") else "down"
        rows.append('<li><span class="badge %s">%s</span> %s</li>' %
                    (cls, c.get("status", "unknown"), c.get("name", "container")))
    return "\n".join(rows) or "<li>no data</li>"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--template", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--host", default="legacy.example.com")
    ap.add_argument("--vpn-ip", default="10.10.71.10")
    ap.add_argument("--gateway", default="10.10.71.1")
    ap.add_argument("--tunnel-ip", default="unknown")
    ap.add_argument("--ping-ms", default="0")
    ap.add_argument("--loss", default="0")
    ap.add_argument("--rx", default="0 KB (0 pkts)")
    ap.add_argument("--tx", default="0 KB (0 pkts)")
    ap.add_argument("--containers", default="[]")
    args = ap.parse_args()

    with open(args.template, encoding="utf-8") as f:
        html = f.read()
    values = dict(
        HOST=args.host,
        VPN_IP=args.vpn_ip,
        GATEWAY=args.gateway,
        TUNNEL_IP=args.tunnel_ip,
        PING_MS=args.ping_ms,
        LOSS=args.loss,
        RX=args.rx,
        TX=args.tx,
        CONTAINERS=render_containers(json.loads(args.containers)),
    )
    for key, value in values.items():
        html = html.replace("{{%s}}" % key, str(value))

    out_dir = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(out_dir, exist_ok=True)
    tmp = args.output + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(html)
    os.replace(tmp, args.output)
    print("written: " + args.output)


if __name__ == "__main__":
    main()
