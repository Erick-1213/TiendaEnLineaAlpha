from flask import Flask, render_template


app = Flask(__name__)


@app.get("/")
@app.get("/repartidor")
def panel_repartidor():
    return render_template("repartidor.html")


if __name__ == "__main__":
    app.run(port=5000)
