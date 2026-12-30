import sqlite3, html
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE users(id INTEGER, name TEXT, pw TEXT, note TEXT)")
db.execute("INSERT INTO users VALUES(1,'student','demo123','My marks: 85')")
db.execute("INSERT INTO users VALUES(2,'admin','demo999','Secret admin note')")

HOME = """<h1>Practice Lab</h1>
<form action=/login>User <input name=user> Password <input name=pw> <button>Login</button></form>
<form action=/search>Search <input name=q> <button>Go</button></form>
<a href='/profile?id=1'>My profile</a>"""

class App(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        p = {k: v[0] for k, v in parse_qs(url.query).items()}
        page = HOME
        if url.path == "/login":
            sql = "SELECT name FROM users WHERE name=? AND pw=?"
            try:
                row = db.execute(sql, (p.get('user',''), p.get('pw',''))).fetchone()
            except sqlite3.Error:
                row = None
            page = "Welcome " + row[0] if row else "Login failed"
        elif url.path == "/search":
            page = "Results for: " + html.escape(p.get("q", ""))
        elif url.path == "/profile" and p.get("id") != "1":
            page = "Access denied"
        elif url.path == "/profile":
            row = db.execute("SELECT name, note FROM users WHERE id=?", (p.get("id"),)).fetchone()
            page = f"{row[0]}: {row[1]}" if row else "Not found"
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(page.encode())

HTTPServer(("127.0.0.1", 5000), App).serve_forever()
