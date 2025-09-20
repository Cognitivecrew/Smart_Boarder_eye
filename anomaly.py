import time, base64, requests, cv2, os
from flask import Flask, request, jsonify, render_template_string, send_from_directory

# --- Utility ---
def inside_polygon(point, polygon):
    if not polygon: return True
    x, y = point
    inside = False
    n = len(polygon)
    for i in range(n):
        x1, y1 = polygon[i]
        x2, y2 = polygon[(i + 1) % n]
        if ((y1 > y) != (y2 > y)) and (x < (x2 - x1) * (y - y1) / (y2 - y1 + 1e-9) + x1):
            inside = not inside
    return inside

# --- Anomaly Detector ---
class AnomalyDetector:
    def __init__(self, loitering_seconds, alert_cooldown, zone_polygon, alert_webhook):
        self.loitering_seconds = loitering_seconds
        self.cooldown = alert_cooldown
        self.zone = zone_polygon
        self.webhook = alert_webhook
        self.last_alert = {}

    def check(self, tracked):
        alerts = []
        for oid, obj in tracked.objects.items():
            if not obj.centroids:
                continue

            cx, cy = obj.centroids[-1]

            # Zone intrusion
            if self.zone and inside_polygon((cx, cy), self.zone):
                if self._can("zone", oid):
                    alerts.append({
                        "type": "zone",
                        "id": oid,
                        "label": obj.label,
                        "box": obj.box,
                        "time": time.time()
                    })

            # Loitering detection
            if len(obj.centroids) >= 10:
                dx = obj.centroids[-1][0] - obj.centroids[0][0]
                dy = obj.centroids[-1][1] - obj.centroids[0][1]
                dist = (dx**2 + dy**2) ** 0.5
                if dist < 20:
                    if self._can("loiter", oid):
                        alerts.append({
                            "type": "loiter",
                            "id": oid,
                            "label": obj.label,
                            "box": obj.box,
                            "time": time.time()
                        })
        return alerts

    def _can(self, key, oid):
        now = time.time()
        last = self.last_alert.get((key, oid), 0)
        if now - last > self.cooldown:
            self.last_alert[(key, oid)] = now
            return True
        return False

    def send(self, alert, frame=None):
        print("[ALERT]", alert)
        if self.webhook:
            payload = dict(alert)
            if frame is not None and "box" in alert:
                x1, y1, x2, y2 = alert["box"]
                if y2 > y1 and x2 > x1:
                    crop = frame[y1:y2, x1:x2]
                else:
                    crop = frame
                _, buf = cv2.imencode(".jpg", crop)
                payload["snapshot_b64"] = base64.b64encode(buf).decode()

            try:
                requests.post(self.webhook, json=payload, timeout=3)
            except Exception as e:
                print("Error sending alert:", e)

# --- Dashboard (Flask server) ---
app = Flask(__name__)
DATA_DIR = "alerts_data"
os.makedirs(DATA_DIR, exist_ok=True)
ALERTS = []

HTML_PAGE = """
<!doctype html>
<html>
<head>
  <title>Smart Border Eye</title>
  <meta http-equiv="refresh" content="5">
  <style>
    body { font-family: Arial, sans-serif; background: #fafafa; color: #222; }
    h1 { text-align: center; color: red; }
    .alert-card {
        background: #fff; padding: 15px; margin: 15px auto;
        border-radius: 10px; box-shadow: 0 2px 6px rgba(0,0,0,0.2);
        width: 90%; max-width: 600px;
    }
    .alert-type { font-size: 1.2em; font-weight: bold; color: #c00; }
    .alert-meta { font-size: 0.9em; color: #555; margin-top: 4px; }
    .snapshot { margin-top: 10px; max-width: 100%; border-radius: 6px; }
  </style>
</head>
<body>
  <h1>🚨 Unauthorized Object Detected 🚨</h1>
  {% if alerts %}
    {% for a in alerts %}
      <div class="alert-card">
        <div class="alert-type">{{a.type | upper}}</div>
        <div class="alert-meta">
          Object: <b>{{a.label or "Unknown"}}</b>
          {% if a.id %} (ID {{a.id}}){% endif %}<br>
          Time: {{a.time_human}}
        </div>
        {% if a.snapshot %}
          <img src="/snap/{{a.snapshot}}" class="snapshot">
        {% endif %}
      </div>
    {% endfor %}
  {% else %}
    <p style="text-align:center; color:#888;">No alerts yet.</p>
  {% endif %}
</body>
</html>
"""

@app.route("/")
def index():
    for a in ALERTS:
        a["time_human"] = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(a["time"]))
    return render_template_string(HTML_PAGE, alerts=ALERTS[:50])

@app.route("/snap/<path:fname>")
def snap(fname):
    return send_from_directory(DATA_DIR, fname)

@app.route("/alert", methods=["POST"])
def alert():
    j = request.get_json(force=True)
    snap = None
    if "snapshot_b64" in j:
        try:
            b = base64.b64decode(j["snapshot_b64"])
            fname = f"{int(time.time() * 1000)}.jpg"
            with open(os.path.join(DATA_DIR, fname), "wb") as f:
                f.write(b)
            snap = fname
        except Exception as e:
            print("Error saving snapshot:", e)

    ALERTS.insert(0, {
        "type": j.get("type"),
        "id": j.get("id"),
        "label": j.get("label"),
        "time": j.get("time", time.time()),
        "snapshot": snap
    })

    if len(ALERTS) > 200:
        ALERTS.pop()

    return jsonify(ok=True)

def run_dashboard():
    app.run("0.0.0.0", 5000, debug=False)


