from flask import Flask, render_template, redirect, request

app = Flask(__name__)

counter_get = 0
counter_put = 0
counter_delete = 0
counter_post = 0

saved_data = {}


@app.route('/')
def main_page():
    text = None

    return render_template('index.html')


@app.route('/request_counter', methods=['GET', 'POST', 'DELETE', 'PUT'])
def counter():
    if request.method == 'GET':
        global counter_get
        counter_get += 1
        return redirect('/')
    elif request.method == 'POST':
        global counter_post
        counter_post += 1
        return redirect("/")
    elif request.method == 'DELETE':
        global counter_delete
        counter_delete += 1
        return redirect("/")
    elif request.method == 'PUT':
        global counter_put
        counter_put += 1
        return redirect("/")


@app.route('/statistics', methods=['GET', 'REQUEST'])
def statistics():
    text = None
    # return redirect('/')
    return render_template('statistics.html', GET=counter_get, POST=counter_post, PUT=counter_put, DELETE=counter_delete)


if __name__ == '__main__':
    app.run()
