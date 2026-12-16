from flask import Flask, redirect, url_for
from services.repartidor_web import repartidor_bp


app = Flask(__name__)
app.register_blueprint(repartidor_bp)


@app.get("/")
def inicio():
    return redirect(url_for("repartidor.panel_repartidor"))


if __name__ == "__main__":
    app.run(port=5000)
