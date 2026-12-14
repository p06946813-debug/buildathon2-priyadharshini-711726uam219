
from flask import Flask, request, render_template_string

app = Flask(__name__)

# BusBuddy AI - Smart Bus Tracking Assistant

buses = [
    {
        "number": "101",
        "origin": "Main Gate",
        "destination": "City College",
        "arrival": "10 minutes"
    },
    {
        "number": "202",
        "origin": "Railway Station",
        "destination": "City College",
        "arrival": "15 minutes"
    },
    {
        "number": "303",
        "origin": "Main Gate",
        "destination": "Bus Stand",
        "arrival": "5 minutes"
    }
]

# HTML and CSS in one file
html = """
<!DOCTYPE html>
<html>
<head>
    <title>BusBuddy AI</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #e0e7ff, #f3e8ff);
            margin: 0;
        }

        nav {
            background: #312e81;
            color: white;
            padding: 18px;
            display: flex;
            justify-content: space-between;
        }

        nav a {
            color: white;
            text-decoration: none;
            margin: 10px;
        }

        .card {
            max-width: 600px;
            margin: 40px auto;
            padding: 30px;
            background: white;
            border-radius: 15px;
            box-shadow: 0 5px 15px #999;
        }

        h1, h2 {
            color: #312e81;
            text-align: center;
        }

        input {
            width: 95%;
            padding: 12px;
            margin: 10px 0;
            border: 1px solid #aaa;
            border-radius: 8px;
        }

        button {
            width: 100%;
            padding: 12px;
            background: #6366f1;
            color: white;
            border: none;
            border-radius: 8px;
            cursor: pointer;
        }

        button:hover {
            background: #4338ca;
        }

        .bus {
            background: #eef2ff;
            padding: 15px;
            margin: 15px 0;
            border-radius: 10px;
        }

        .bus h3 {
            color: #4338ca;
        }
    </style>
</head>

<body>

<nav>
    <h2 style="color:white;">🚌 BusBuddy AI</h2>
    <div>
        <a href="/">Home</a>
        <a href="/about">About</a>
    </div>
</nav>

<div class="card">

{% if page == 'home' %}

    <h1>Smart Bus Tracking Assistant</h1>

    <p style="text-align:center;">
        Find your bus and plan your journey easily!
    </p>

    <form action="/search" method="POST">

        <input type="text"
               name="origin"
               placeholder="Starting location"
               required>

        <input type="text"
               name="destination"
               placeholder="Destination"
               required>

        <button type="submit">Search Bus</button>

    </form>

    {% if results is not none %}

        <h2>Available Buses</h2>

        {% if results %}

            {% for bus in results %}

                <div class="bus">
                    <h3>🚌 Bus Number: {{ bus.number }}</h3>
                    <p>From: {{ bus.origin }}</p>
                    <p>To: {{ bus.destination }}</p>
                    <p>Estimated Arrival: {{ bus.arrival }}</p>
                </div>

            {% endfor %}

        {% else %}

            <p>No buses found for this route.</p>

        {% endif %}

    {% endif %}

{% else %}

    <h1>About BusBuddy AI</h1>

    <p>
        BusBuddy AI is a smart bus tracking and travel
        assistant designed to make public transportation
        easier and more convenient.
    </p>

    <h2>Our Features</h2>

    <p>1. Smart bus route searching.</p>
    <p>2. Bus arrival time information.</p>
    <p>3. Easy destination selection.</p>
    <p>4. User-friendly interface.</p>
    <p>5. Future AI-based travel assistance.</p>

{% endif %}

</div>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(
        html, page="home", results=None
    )


@app.route("/search", methods=["POST"])
def search():

    origin = request.form.get("origin", "").strip()
    destination = request.form.get("destination", "").strip()

    results = []

    for bus in buses:
        if (bus["origin"].lower() == origin.lower()
                and bus["destination"].lower() == destination.lower()):
            results.append(bus)

    return render_template_string(
        html, page="home", results=results
    )


@app.route("/about")
def about():
    return render_template_string(
        html, page="about", results=None
    )


if __name__ == "__main__":
    app.run(debug=True, port=8000)
