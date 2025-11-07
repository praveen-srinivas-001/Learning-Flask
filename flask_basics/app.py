from flask import Flask, request, make_response

app = Flask(__name__)


@app.route('/')
def index():
    return "<h1>welcome to flask</h1>"

@app.route('/hello')
def hello():
    return "<h1> intro to new routes </h1>" \
    "<p>This route is to display content in seperate route.</p>"

#<name> is dynamic here
@app.route('/greet/<name>')
def greet(name):
    return f"hello, {name}"

@app.route('/add/<int:number1>/<int:number2>')
def add(number1, number2):
    return f"{number1} + {number2} = {number1+number2}"

@app.route('/handle_url_params')
def handle_prams():
    # print(str(request.args))
    if 'greeting' in request.args.keys() and 'name' in request.args.keys():
        greeting = request.args['greeting'] # it will raise a bad request error
        name = request.args.get('name') # it will return none.
        return f'{greeting}, {name}'
    else:
        return "some params are missing."


@app.route('/login')
def handle_login():
    if 'username' in request.args.keys() and 'password' in request.args.keys():
        username = request.args['username'] # it will raise a bad request error
        password = request.args.get('password') # it will return none.
        if username=='vanitha' and password=='vanijoy4ever':
            return "you have logged in successfully"
        else:
            return "invalid username or password"
    else:
        return "some params are missing"

        
    

# curl.exe -X GET http://127.0.0.1:5555/methods
# curl.exe -X POST http://127.0.0.1:5555/methods

@app.route('/methods', methods=['GET', 'POST'])
def method():
    if request.method == 'GET':
        return "you made a get request"
    elif request.method == 'POST':
        return "you made a post request"


# make a custom response
@app.route('/handle_custom_response')
def handle_response():
    response = make_response("THIS IS THE CONTENT RETURNED IN THIS SPECIFIC ENDPOINT")
    response.status_code = 202
    response.headers['content-type'] = "application/oclet-stream"
    return response

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5555, debug=True)