from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>ECS Deploy Testing</title>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
      background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      color: #fff;
    }
    .card {
      background: rgba(255,255,255,0.05);
      border: 1px solid rgba(255,255,255,0.1);
      border-radius: 20px;
      padding: 60px 80px;
      text-align: center;
      backdrop-filter: blur(10px);
      box-shadow: 0 25px 50px rgba(0,0,0,0.4);
      max-width: 520px;
      width: 90%;
    }
    .badge {
      display: inline-block;
      background: rgba(83, 202, 131, 0.15);
      color: #53ca83;
      border: 1px solid rgba(83, 202, 131, 0.3);
      border-radius: 20px;
      padding: 6px 18px;
      font-size: 13px;
      font-weight: 600;
      letter-spacing: 1px;
      text-transform: uppercase;
      margin-bottom: 28px;
    }
    .dot {
      display: inline-block;
      width: 8px; height: 8px;
      background: #53ca83;
      border-radius: 50%;
      margin-right: 6px;
      animation: pulse 1.5s infinite;
    }
    @keyframes pulse {
      0%, 100% { opacity: 1; }
      50% { opacity: 0.3; }
    }
    h1 {
      font-size: 36px;
      font-weight: 700;
      line-height: 1.2;
      margin-bottom: 16px;
      background: linear-gradient(90deg, #e0e7ff, #a5b4fc);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }
    p {
      color: rgba(255,255,255,0.55);
      font-size: 16px;
      line-height: 1.6;
      margin-bottom: 40px;
    }
    .pills {
      display: flex;
      gap: 12px;
      justify-content: center;
      flex-wrap: wrap;
    }
    .pill {
      background: rgba(255,255,255,0.08);
      border: 1px solid rgba(255,255,255,0.12);
      border-radius: 10px;
      padding: 10px 20px;
      font-size: 13px;
      color: rgba(255,255,255,0.7);
    }
    .pill span { margin-right: 6px; }
  </style>
</head>
<body>
  <div class="card">
    <div class="badge"><span class="dot"></span>Live</div>
    <h1>Welcome to ECS<br>Deploy Testing</h1>
    <p>Your Flask app is running successfully on AWS Fargate. Deployment pipeline is active and healthy.</p>
    <div class="pills">
      <div class="pill"><span>&#x1F40D;</span>Python / Flask</div>
      <div class="pill"><span>&#x1F433;</span>Docker</div>
      <div class="pill"><span>&#x2601;&#xFE0F;</span>AWS ECS</div>
    </div>
  </div>
</body>
</html>
""", 200, {"Content-Type": "text/html"}

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=False)