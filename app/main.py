"""Starter build for Lab 0; copy the checkpoint after building the functional MVP."""
import html
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


def badge():
    number = os.getenv("APP_BUILD_NUMBER")
    attempt = os.getenv("APP_BUILD_ATTEMPT", "1")
    label = f"Build {number}" + (f".{attempt}" if attempt != "1" else "") if number else "Local build"
    tag = os.getenv("APP_VERSION", "local")
    return f'<footer class="build-badge" title="Image tag: {html.escape(tag)}"><code>{html.escape(label)}</code></footer>'

def heading():
    return Path(__file__).with_name("heading.txt").read_text().strip()

class Handler(BaseHTTPRequestHandler):
    def respond(self, code, body, kind="text/html; charset=utf-8"):
        payload = body.encode()
        self.send_response(code)
        self.send_header("Content-Type", kind)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def do_GET(self):
        from app.router import open_db
        with open_db() as db:
            if self.path == "/health":
                return self.respond(200, '{"ok":true}', "application/json")
            if self.path != "/":
                return self.respond(404, "Not found")
            rows = db.execute("SELECT * FROM cases ORDER BY id DESC").fetchall()
            cards = ''.join(card(row) for row in rows) or """<div class="empty-state">
                <p>No requests in the queue.</p>
                <p>Try submitting a synthetic request using the form above.</p>
            </div>"""
        css = Path(__file__).with_name("style.css").read_text()
        self.respond(200, f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>{esc(heading())}</title>
<style>{css}</style></head><body><main><header>
<p>CONTACT CENTRE · SYNTHETIC DEMO</p>
<h1>{esc(heading())}</h1>
<p>Suggested routing only. Never enter real resident information.</p>
</header>

<section aria-labelledby="intake">
<h2 id="intake">New request</h2>
<form method="post" action="/requests">
<label for="message">Synthetic resident message</label>
<textarea id="message" name="message" maxlength="500" required placeholder="Enter a message in any supported language (English, French, Spanish, Chinese, Arabic)..."></textarea>
<button type="submit">Draft &amp; route</button>
</form>
</section>

<section aria-labelledby="queue">
<h2 id="queue">Review queue</h2>
<div class="request-list">
{cards}
</div>
</section>
</main>{badge()}</body></html>""")

    def do_POST(self):
        from urllib.parse import parse_qs, urlsplit

        from app.router import add_case, decide, open_db
        try:
            n = int(self.headers.get("Content-Length", "0"))
            if not 0 < n <= 4096:
                raise ValueError("Invalid form size")
            values = parse_qs(self.rfile.read(n).decode(), max_num_fields=4)
            path = urlsplit(self.path).path
            with open_db() as db:
                if path == "/requests":
                    add_case(db, values.get("message", [""])[0])
                elif path.startswith("/decisions/"):
                    decide(db, int(path.split("/")[-1]), values.get("action", [""])[0],
                           values.get("replacement", [""])[0])
                else:
                    return self.respond(404, "Not found")
        except (ValueError, UnicodeError):
            return self.respond(400, "Unable to process form")
        self.send_response(303)
        self.send_header("Location", "/")
        self.end_headers()


def esc(v):
    return html.escape(str(v))

def card(row):
    import json
    r = json.loads(row["route"])
    
    # Status badge classes
    status_class = f"status-{row['status']}"
    
    # Card classes based on status
    card_classes = f"card {row['status']}"
    
    # Display original text and destination
    original_text_display = f'''<div class="message-display">
<strong>Original message:</strong>
<div dir="auto">{esc(row["message"])}</div>
</div>''' if row["message"] else ""
    
    destination_display = f'''<div class="info-item">
<span class="info-label">Destination:</span>
<span class="info-value">{esc(r["department"])} ({esc(r["topic"])})</span>
</div>''' if r["department"] else ""
    
    # Draft section
    if r["source"]:
        draft = f'''<div class="draft-section">
<dl>
<dt>Source</dt>
<dd>{esc(r["source"])}</dd>
<dt>Suggested reply</dt>
<dd dir="auto">{esc(r["reply"])}</dd>
<dt>English reply · machine-assisted</dt>
<dd>{esc(r["reply_en"])}</dd>
</dl>
</div>'''
    else:
        draft = '''<div class="no-draft-message">
<strong>Human specialist required.</strong> No answer drafted.
</div>'''
    
    # Keep holds out of the approval path
    decision = ""
    if r["source"] and row["status"] == "pending":
        decision = f'''
<div class="action-buttons">
<form method="post" action="/decisions/{row["id"]}" style="display:inline;">
<button type="submit" name="action" value="approve">Approve internally</button>
</form>
<form method="post" action="/decisions/{row["id"]}" style="display:inline;">
<button type="submit" name="action" value="reject" class="danger">Reject</button>
</form>
</div>
<form method="post" action="/decisions/{row["id"]}">
<label for="replacement-{row["id"]}">Source-grounded replacement</label>
<select id="replacement-{row["id"]}" name="replacement">
<option value="{esc(r["reply"])}">{esc(r["reply"])}</option>
<option value="{esc(r["alternate"])}">{esc(r["alternate"])}</option>
</select>
<button type="submit" name="action" value="edit" class="secondary">Save edit for review</button>
</form>'''
    
    # Info grid content
    info_grid_content = f'''
<div class="info-item">
<span class="info-label">Language:</span>
<span class="info-value">{esc(r["language"])}</span>
</div>
<div class="info-item">
<span class="info-label">Topic:</span>
<span class="info-value">{esc(r["topic"])}</span>
</div>
<div class="info-item">
<span class="info-label">Department:</span>
<span class="info-value">{esc(r["department"])}</span>
</div>
<div class="info-item">
<span class="info-label">Urgency:</span>
<span class="info-value">{esc(r["urgency"])}</span>
</div>
<div class="info-item">
<span class="info-label">Asset:</span>
<span class="info-value">{esc(r["asset"] or "None")}</span>
</div>
{destination_display}'''
    
    # English translation display
    english_translation = f'''<div class="message-display">
<strong>English message · machine-assisted:</strong>
<div>{esc(r["message_en"])}</div>
</div>''' if r["message_en"] else ""
    
    return f'''<article class="{card_classes}">
<h3>
Request {row["id"]}
<span class="card-status {status_class}">{esc(row["status"]).upper()}</span>
</h3>

<div class="card-info-grid">
{info_grid_content}
</div>

{original_text_display}
{english_translation}
{draft}
{decision}
</article>'''


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8002), Handler).serve_forever()
