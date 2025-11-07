from flask import Flask, render_template, redirect, url_for

app = Flask(__name__, template_folder='templates')


@app.route('/')
def index():
    mylist = [10,20,30,49]
    name = ['gowtham','sam','karthika','']
    return render_template('index.html', items=mylist, name_list=name)

@app.route('/whatever')
def filters():
    some_text = 'hello kaar'
    return render_template('filters.html', msg = some_text)

@app.route('/redirect_endpoint')
def redirect_endpoint():
    return redirect(url_for('filters'))

# template filter are function used in templates with | operator
@app.template_filter('reverse_string')
def reverse_string(s):
    return s[::-1]

@app.template_filter('repeat')
def repeat(s, times=2):
    return s*times

@app.template_filter('alternate_case')
def alternate_case(s):
    return ''.join([c.upper() if i%2==0 else c.lower() for i, c in enumerate(s)])

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)