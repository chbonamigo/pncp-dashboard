from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

PNCP_BASE_URL = "https://pncp.gov.br/api/pncp/v1"


@app.route("/api/<path:endpoint>", methods=["GET"])
def proxy(endpoint):
    url = f"{PNCP_BASE_URL}/{endpoint}"
    params = request.args.to_dict()

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return jsonify(response.json()), response.status_code
    except requests.exceptions.HTTPError as e:
        return jsonify({"erro": str(e)}), response.status_code
    except requests.exceptions.RequestException as e:
        return jsonify({"erro": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
