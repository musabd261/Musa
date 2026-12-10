#!/usr/bin/env python3
"""Simple FTP server (loopback-only by default).

Usage:
    python3 ftp_server.py [host] [port] [username] [password]

Defaults:
    host=127.0.0.1  port=2121  user=user  pass=pass  root=./ftp_root

Only listens on 127.0.0.1 by default. Do NOT expose it to a public
network without adding TLS and strong credentials.
"""

import os
import sys

from pyftpdlib.authorizers import DummyAuthorizer
from pyftpdlib.handlers import FTPHandler
from pyftpdlib.servers import FTPServer


def main() -> None:
    host = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
    port = int(sys.argv[2]) if len(sys.argv) > 2 else 2121
    username = sys.argv[3] if len(sys.argv) > 3 else "user"
    password = sys.argv[4] if len(sys.argv) > 4 else "pass"

    ftp_root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ftp_root")
    os.makedirs(os.path.join(ftp_root, "public"), exist_ok=True)

    authorizer = DummyAuthorizer()
    authorizer.add_user(username, password, ftp_root, perm="elradfmwMT")
    authorizer.add_anonymous(os.path.join(ftp_root, "public"), perm="elr")

    handler = FTPHandler
    handler.authorizer = authorizer
    handler.banner = "Welcome to the sandbox FTP server."
    handler.passive_ports = range(60000, 60100)

    server = FTPServer((host, port), handler)
    print(f"FTP root : {ftp_root}")
    print(f"Listening: {host}:{port}  (login: {username} / anonymous readonly)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down.")
        server.close_all()


if __name__ == "__main__":
    main()
