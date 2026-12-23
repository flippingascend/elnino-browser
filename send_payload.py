#!/usr/bin/env python3
"""
PS5 Payload Sender  (network ELF loader client).

After the jailbreak + a payload loader (etaHEN / PLDMGR / ps5-payload-sdk elfldr)
is running and listening on the console, this sends an .elf to it over TCP.

Default loader port is 9021 (etaHEN elf loader / ps5-payload-sdk). PLDMGR and some
loaders use 9020 or 9090 - pass --port to match whatever your loader shows on screen.

Usage:
    python send_payload.py 192.168.1.50 payloads/pldmgr.elf
    python send_payload.py 192.168.1.50 payloads/ftp.elf --port 9020

Tip: run serve.py to host the web page; run this to push an .elf to a listening loader.
"""
import argparse
import socket
import sys
import os

def main():
    ap = argparse.ArgumentParser(description="Send an ELF payload to a listening PS5 loader.")
    ap.add_argument("ip", help="PS5 IP address, e.g. 192.168.1.50")
    ap.add_argument("elf", help="path to the .elf payload")
    ap.add_argument("--port", type=int, default=9021, help="loader port (default 9021)")
    ap.add_argument("--timeout", type=float, default=10.0, help="connect timeout seconds")
    args = ap.parse_args()

    if not os.path.isfile(args.elf):
        print("error: file not found: %s" % args.elf)
        sys.exit(1)

    data = open(args.elf, "rb").read()
    size = len(data)
    print("payload : %s (%d bytes)" % (args.elf, size))
    print("target  : %s:%d" % (args.ip, args.port))

    try:
        with socket.create_connection((args.ip, args.port), timeout=args.timeout) as s:
            s.settimeout(args.timeout)
            s.sendall(data)
            # Most loaders read until the socket is closed, so half-close the write side.
            try:
                s.shutdown(socket.SHUT_WR)
            except OSError:
                pass
            print("sent    : OK - %d bytes delivered." % size)
            # Some loaders echo a status byte/line; read briefly, ignore if none.
            try:
                reply = s.recv(256)
                if reply:
                    print("reply   : %r" % reply)
            except socket.timeout:
                pass
    except ConnectionRefusedError:
        print("error   : connection refused - is the loader running and listening on port %d?" % args.port)
        sys.exit(2)
    except socket.timeout:
        print("error   : timed out - check the IP, that both devices are on the same LAN, and the port.")
        sys.exit(2)
    except OSError as e:
        print("error   : %s" % e)
        sys.exit(2)

if __name__ == "__main__":
    main()
