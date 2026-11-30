from pathlib import Path

from flask import Flask, render_template


base_dir = Path(__file__).resolve().parent

app = Flask(__name__)

cert = str(base_dir / "uk.crt")
key = str(base_dir / "uk.key")
context = (cert, key)


@app.route("/", methods=["POST", "GET"])
def mainpage():
    return render_template("main.html")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=443, ssl_context=context)

