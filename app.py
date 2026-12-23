import flask
import sys

port = 1234
for arg in sys.argv[1:]:
    if arg.startswith('PORT='):
        port = int(arg.split('=')[1])

app = flask.Flask(__name__)
tasks = []
history_list = []
'''
action_id task_name action
'''
@app.route('/')
def index():
    return flask.render_template('index.html', tasks = tasks)

@app.route('/submit_todo', methods = ['POST'])
def add_TODO():
    todo = flask.request.form['TODO']
    if todo:
        tasks.append(todo)
        log = {
            'action_id': len(history_list) + 1,
            'task_name': todo,
            'action': '+',
        }
        history_list.append(log)
    return flask.redirect(flask.url_for('index'))

@app.route('/delete_todo/<int:id>', methods = ['POST'])
def delete(id: int):


    if 0 <= id < len(tasks):
        log = {
            'action_id': len(history_list) + 1,
            'task_name': tasks[id],
            'action': '-',
        }
        history_list.append(log)
        tasks.pop(id)

    return flask.redirect(flask.url_for('index'))

@app.route('/history', methods = ['POST', 'GET'])
def history():
    return flask.render_template('history.html', hist = history_list)



if __name__ == '__main__':

    app.run(host='127.0.0.1',
            port=port)
