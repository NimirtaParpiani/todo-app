# My To-Do List App

A simple, clean to-do list web app built with Flask. Add tasks, mark them done, delete them when you're finished — and your list is saved automatically, so it's still there the next time you run the app.

## Features

- **Add tasks** through a simple form on the homepage
- **Mark tasks as done** — completed tasks are shown with a strikethrough
- **Delete tasks** you no longer need
- **Persistent storage** — tasks are saved to a JSON file, so they survive restarting the server
- **Live task counter** — see your total, completed, and incomplete task counts at a glance
- Input validation to prevent adding empty or blank tasks

## Built With

- **Python**
- **Flask** — web framework
- **Jinja2** — HTML templating (built into Flask)
- **HTML/CSS** — layout and styling
- **JSON** — for saving task data between sessions

## Running It Locally

1. **Clone the repository**
   ```
   git clone https://github.com/NimirtaParpiani/todo-app.git
   cd todo-app
   ```

2. **Make sure Python is installed** on your machine ([python.org](https://python.org) if not)

3. **Install Flask**
   ```
   pip install flask
   ```
   (If `pip` isn't recognized, try `python -m pip install flask`)

4. **Run the app**
   ```
   python app.py
   ```

5. **Open it in your browser**
   Go to [http://127.0.0.1:5000](http://127.0.0.1:5000)

## What I Learned Building This

This was my first Flask project, built from the ground up while learning Python, Flask, and web development fundamentals. Along the way I worked through some real debugging challenges, including issues with how tasks were being identified and updated correctly.

## Possible Future Improvements

- User accounts, so multiple people can keep their own separate lists
- Due dates and task categories