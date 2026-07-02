import json

from flask import Flask, request, jsonify

app = Flask(__name__)


def parse_body():
    raw_body = request.get_data(as_text=True)
    if not raw_body:
        return raw_body
    try:
        return json.loads(raw_body)
    except (ValueError, TypeError):
        return raw_body


@app.route("/", defaults={"path": ""}, methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS", "HEAD"])
@app.route("/<path:path>", methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS", "HEAD"])
def mirror(path):
    return jsonify({
        "method": request.method,
        "path": "/" + path,
        "body": parse_body(),
        "headers": dict(request.headers),
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
