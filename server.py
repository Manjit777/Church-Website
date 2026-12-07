import os
import sys
import json
import sqlite3
import mimetypes
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

PORT = 3000
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, "messages.db")

def init_db():
    with sqlite3.connect(DB_FILE) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                subject TEXT,
                message TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()

class ChurchBackendHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()

    def do_GET(self):
        parsed_url = urlparse(self.path)
        
        # API to fetch messages for admin view
        if parsed_url.path == "/api/messages":
            self.handle_get_messages()
        else:
            super().do_GET()

    def do_POST(self):
        parsed_url = urlparse(self.path)

        # Contact form submission API
        if parsed_url.path == "/api/contact":
            self.handle_contact_submit()
        elif parsed_url.path == "/api/messages/delete":
            self.handle_delete_message()
        else:
            self.send_error(404, "Endpoint not found")

    def handle_contact_submit(self):
        content_length = int(self.headers.get("Content-Length", 0))
        post_data = self.rfile.read(content_length).decode("utf-8")

        # Support both JSON and URL-encoded form submissions
        data = {}
        if "application/json" in self.headers.get("Content-Type", ""):
            try:
                data = json.loads(post_data)
            except Exception:
                data = {}
        else:
            parsed = parse_qs(post_data)
            data = {k: v[0] for k, v in parsed.items()}

        name = data.get("name", "").strip()
        email = data.get("email", "").strip()
        subject = data.get("subject", "general").strip()
        message = data.get("message", "").strip()

        if not name or not email or not message:
            self.send_json_response(400, {
                "status": "error",
                "message": "Name, email, and message are required."
            })
            return

        try:
            with sqlite3.connect(DB_FILE) as conn:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO messages (name, email, subject, message) VALUES (?, ?, ?, ?)",
                    (name, email, subject, message)
                )
                conn.commit()
                msg_id = cursor.lastrowid

            self.send_json_response(200, {
                "status": "success",
                "message": "Thank you! Your message and prayer request have been received.",
                "id": msg_id
            })
        except Exception as e:
            self.send_json_response(500, {
                "status": "error",
                "message": f"Database error: {str(e)}"
            })

    def handle_get_messages(self):
        try:
            with sqlite3.connect(DB_FILE) as conn:
                conn.row_factory = sqlite3.Row
                cursor = conn.cursor()
                cursor.execute("SELECT id, name, email, subject, message, created_at FROM messages ORDER BY id DESC")
                rows = [dict(row) for row in cursor.fetchall()]

            self.send_json_response(200, {
                "status": "success",
                "count": len(rows),
                "messages": rows
            })
        except Exception as e:
            self.send_json_response(500, {
                "status": "error",
                "message": f"Could not retrieve messages: {str(e)}"
            })

    def handle_delete_message(self):
        content_length = int(self.headers.get("Content-Length", 0))
        post_data = self.rfile.read(content_length).decode("utf-8")
        try:
            data = json.loads(post_data)
            msg_id = data.get("id")
            if msg_id:
                with sqlite3.connect(DB_FILE) as conn:
                    conn.execute("DELETE FROM messages WHERE id = ?", (msg_id,))
                    conn.commit()
                self.send_json_response(200, {"status": "success", "message": "Message deleted."})
                return
        except Exception:
            pass
        self.send_json_response(400, {"status": "error", "message": "Invalid message ID."})

    def send_json_response(self, code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

def run():
    init_db()
    server_address = ("", PORT)
    httpd = ThreadingHTTPServer(server_address, ChurchBackendHandler)
    print(f"Church Website Backend running live on http://localhost:{PORT}")
    print(f"Database located at: {DB_FILE}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server.")
        httpd.server_close()

if __name__ == "__main__":
    run()
