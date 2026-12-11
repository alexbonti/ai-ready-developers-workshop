import http.server, sys, functools
class H(http.server.SimpleHTTPRequestHandler):
    def guess_type(self, path):
        return 'text/plain; charset=utf-8' if str(path).endswith('.md') else super().guess_type(path)
    def log_message(self, *a): pass
http.server.ThreadingHTTPServer(('127.0.0.1', int(sys.argv[1])), functools.partial(H, directory=sys.argv[2])).serve_forever()
