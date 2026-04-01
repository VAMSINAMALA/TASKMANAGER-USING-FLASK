import os
from flask import Flask, request, render_template, redirect, url_for
from datetime import date

app = Flask(__name__)

# Date
datetoday2 = date.today().strftime("%d-%B-%Y")

# Ensure file exists
if not os.path.exists('tasks.txt'):
    with open('tasks.txt', 'w'):
        pass


# -------- FUNCTIONS -------- #

def get_tasks():
    with open('tasks.txt', 'r') as f:
        return f.readlines()


def save_tasks(tasks):
    with open('tasks.txt', 'w') as f:
        f.writelines(tasks)


# -------- ROUTES -------- #

@app.route('/')
def home():
    tasks = get_tasks()
    return render_template('home.html',
                           datetoday2=datetoday2,
                           tasklist=tasks,
                           l=len(tasks))


@app.route('/addtask', methods=['POST'])
def add_task():
    task = request.form.get('newtask')

    if task and task.strip():
        with open('tasks.txt', 'a') as f:
            f.write(task.strip() + '\n')

    return redirect(url_for('home'))


@app.route('/deltask', methods=['POST'])
def delete_task():
    index = int(request.form.get('deltaskid'))
    tasks = get_tasks()

    if 0 <= index < len(tasks):
        tasks.pop(index)
        save_tasks(tasks)

    return redirect(url_for('home'))


@app.route('/clear')
def clear():
    open('tasks.txt', 'w').close()
    return redirect(url_for('home'))


# -------- RUN -------- #
if __name__ == '__main__':
    app.run(debug=True)