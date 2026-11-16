"""Serves the built site on this computer the way a host would: folder addresses, and 404.html for a miss.

    python3 -I -B tools/serve.py              build the site, then serve _site/ at http://127.0.0.1:8770/
    python3 -I -B tools/serve.py --port 9000  on another port
    python3 -I -B tools/serve.py --no-build   serve what is already in _site/

For looking at the site while working on it. It listens on this computer only, and tells the browser
to keep nothing, so a rebuild shows on the next reload. Standard library only.
"""
import argparse
import functools
import http.server
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, '_site')


class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()

    def send_error(self, code, message=None, explain=None):
        """A miss gets the site's own not-found page, as it will on the host."""
        page = os.path.join(SITE, '404.html')
        if code != 404 or not os.path.isfile(page):
            return super().send_error(code, message, explain)
        body = open(page, 'rb').read()
        self.send_response(404)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        if self.command != 'HEAD':
            self.wfile.write(body)

    def log_message(self, fmt, *args):
        if str(args[1] if len(args) > 1 else '').startswith(('4', '5')):   # only what went wrong is worth a line
            super().log_message(fmt, *args)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--port', type=int, default=8770)
    ap.add_argument('--no-build', action='store_true')
    args = ap.parse_args()
    if not args.no_build:
        subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'tools', 'build_site.py')], check=True)
    if not os.path.isdir(SITE):
        sys.exit('serve: _site/ does not exist; run without --no-build')
    server = http.server.ThreadingHTTPServer(('127.0.0.1', args.port), functools.partial(Handler, directory=SITE))
    print(f'Wisdom Library at http://127.0.0.1:{args.port}/ (Ctrl+C to stop)', flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == '__main__':
    main()
