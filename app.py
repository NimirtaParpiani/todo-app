from flask import Flask, render_template, request, redirect, url_for
import json

app = Flask(__name__)


def load_tasks():
    with open("tasks.json", 'r') as file:
        tasks = json.load(file)
    return tasks


tasks = load_tasks()


def save_tasks():
    with open("tasks.json", 'w') as file:
        json.dump(tasks, file, indent=2)


@app.route("/")
def home():
    completed = 0
    pending = 0
    for task in tasks:
        if task['done']:
            completed += 1
        else:
            pending += 1
    return render_template('index.html', tasks=tasks, completed=completed, pending=pending)


@app.route("/addtask", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        new_task_title = request.form["task_title"]

        all_ids = []
        for task in tasks:
            all_ids.append(task['id'])
        next_id = max(all_ids) + 1

        tasks.append(
            {'id': next_id, 'title': new_task_title, 'done': False})
        save_tasks()
        print(tasks)
        return redirect(url_for('home'))
    else:
        return render_template('add.html')


@app.route("/done/<int:task_id>")
def mark_done(task_id):
    for task in tasks:
        if task['id'] == task_id:
            task['done'] = True
    save_tasks()
    return redirect(url_for('home'))


@app.route("/delete_task/<int:task_id>")
def delete(task_id):
    for task in tasks:
        if task['id'] == task_id:
            tasks.remove(task)
    save_tasks()
    return redirect(url_for('home'))


if __name__ == "__main__":
    app.run(debug=True)
