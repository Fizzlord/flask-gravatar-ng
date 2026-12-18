from flask import Flask, render_template_string
from flask_gravatar import Gravatar

app = Flask(__name__)
Gravatar(app, size=100, default="retro")

with app.test_request_context():
    print(render_template_string("{{ 'test@example.com' | gravatar }}"))