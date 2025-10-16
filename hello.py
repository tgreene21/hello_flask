from flask import Flask

app = Flask(__name__)

def make_bold(func):
    def wrapper():
        return f"<b>{func()}</b>"

    return wrapper

def make_emphasis(func):
    def wrapper():
        return f"<em>{func()}</em>"
    return wrapper

def make_underline(func):
    def wrapper():
        return f"<u>{func()}</u>"
    return wrapper

@app.route("/")
def hello_world():
    return ("<h1 style='text-align: center'>Hello, World!</h1>"
            "<p>This is a paragraph</p>"
            "<img src = 'https://i.giphy.com/media/v1.Y2lkPTc5MGI3NjExZWpxd3k5ZzF4dHB1NzlveDBhaDllYzVwNHcyNzhhcml6M3hnMGhmaiZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9dg/kfJ7WqMX8r8mrgxf98/giphy-downsized-large.gif'/>")

@app.route("/bye")
@make_bold
@make_emphasis
@make_underline
def bye():
    return "Bye!"

@app.route("/<name>/<int:number>")
def greet(name, number):
    return f"Hello {name}, you are {number} years old!"

if __name__ == "__main__":
    app.run(debug=True)