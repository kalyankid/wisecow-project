from flask import Flask
import random

app = Flask(__name__)

quotes = [
    "The cow says: Moo!",
    "Be happy, stay positive!",
    "Keep coding, keep learning!",
    "Wisdom from the cow: Never give up!"
]

@app.route('/')
def home():
    return f"<h2>{random.choice(quotes)}</h2>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
