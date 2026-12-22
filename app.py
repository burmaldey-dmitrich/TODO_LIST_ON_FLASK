import flask
import sys

port = 1234
for arg in sys.argv[1:]:
    if arg.startswith('PORT='):
        port = int(arg.split('=')[1])

app = flask.Flask(__name__)
tasks = []


@app.route('/')
def index():
    return flask.render_template('index.html', tasks = tasks)

@app.route('/submit_todo', methods = ['POST'])
def add_TODO():
    global tasks
    todo = flask.request.form['TODO']
    if todo: tasks.append(todo)
    return flask.redirect(flask.url_for('index'))

@app.route('/delete_todo/<int:id>', methods = ['POST'])
def delete(id: int):
    global tasks

    if 0 <= id < len(tasks): tasks.pop(id)
    return flask.redirect(flask.url_for('index'))



if __name__ == '__main__':

    app.run(host='127.0.0.1',
            port=port)
