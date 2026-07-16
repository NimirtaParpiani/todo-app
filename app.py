from flask import Flask, render_template

app = Flask(__name__)

tasks = [
    {
        'title': 'Buy Milk',
        'done': True
    },
    {
        'title': 'Buy Grocery',
        'done': False
    },
    {
        'title': 'Do Homework',
        'done': True
    },
    {
        'title': 'Build Project',
        'done': True
    },
    {
        'title': 'Walk 20 minutes',
        'done': False
    }
]


@app.route("/")
def home():
    return render_template('index.html', tasks=tasks)


if __name__ == "__main__":
    app.run(debug=True)
