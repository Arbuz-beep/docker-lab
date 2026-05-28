
from flask import Flask, jsonify
import os

thsishi = Flask(__name__)

@thsishi.route("/")
def index():
    return jsonify({
        "status": "normalno",
        "hostname": os.environ.get("HOSTNAME", "who?"),
        "message": "this web is su67ck"
  })
if __name__ == "__main__":
    thsishi.run(host="0.0.0.0", port=5000)
