from flask import Flask, render_template, request, redirect, url_for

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


@app.route("/addtask", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        new_task_title = request.form["task_title"]
        tasks.append({'title': new_task_title, 'done': False})
        print(tasks)
        return redirect(url_for('home'))
    else:
        return render_template('add.html')


if __name__ == "__main__":
    app.run(debug=True)
