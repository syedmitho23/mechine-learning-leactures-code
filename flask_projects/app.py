from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def test():
    fruits = ["Apple", "Mango", "Banana", "Orange"]   # list
    return render_template('test.html', items = fruits)

if __name__ == '__main__':
    app.run(debug=True)