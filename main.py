from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import webbrowser


HOST = "127.0.0.1"
PORT = 8000


def main():
    server = ThreadingHTTPServer((HOST, PORT), SimpleHTTPRequestHandler)
    url = f"http://{HOST}:{PORT}/index.html"
    print(f"Birthday age checker is running at {url}")
    webbrowser.open(url)
    server.serve_forever()


if __name__ == "__main__":
    main()
