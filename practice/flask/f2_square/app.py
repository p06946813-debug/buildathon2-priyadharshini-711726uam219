"""
🟡 MEDIUM · Exercise F2: Square of a number
Task: visiting /square/7 shows "7 × 7 = 49". Any number should work: /square/12 shows 144."""

from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Home</h1><a href='/square/7'>Square of 7</a>"


# TODO 1: Route for square
@app.route("/square/<int:n>")
def square(n):
    # TODO 2: Calculate square
    return f"<h1>{n} × {n} = {n*n}</h1><a href='/'>Home</a>"


# TODO 4: Route for cube
@app.route("/cube/<int:n>")
def cube(n):
    return f"<h1>{n} × {n} × {n} = {n*n*n}</h1><a href='/'>Home</a>"


if __name__ == "__main__":
    app.run(debug=True, port=8000)
