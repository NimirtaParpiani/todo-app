from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

total_tasks = 5
tasks = [
    {
        'id': 1,
        'title': 'Buy Milk',
        'done': True
    },
    {
        'id': 2,
        'title': 'Buy Grocery',
        'done': False
    },
    {
        'id': 3,
        'title': 'Do Homework',
        'done': False
    },
    {
        'id': 4,
        'title': 'Build Project',
        'done': False
    },
    {
        'id': 5,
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


@app.route("/done/<int:task_id>")
def mark_done(task_id):
    tasks[task_id]['done'] = True
    return redirect(url_for('home'))
 

@app.route("/delete_task/<int:task_id>")
def delete(task_id):
    for task in tasks:
        if task['id'] == task_id:
            tasks.remove(task)
    return redirect(url_for('home'))


if __name__ == "__main__":
    app.run(debug=True)
