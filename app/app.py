# Nerwys Shop - Advanced Version (Flask + SQLite + Login)
# Install: pip install flask flask_sqlalchemy flask_login

from flask import Flask, render_template_string, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret123'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///nerwys.db'

db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

# Models
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(100))

class Item(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    game = db.Column(db.String(100))
    amount = db.Column(db.String(100))
    price = db.Column(db.String(100))
    contact = db.Column(db.String(100))
    user_id = db.Column(db.Integer)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

HTML = """
<h1>Nerwys Shop</h1>

{% if current_user.is_authenticated %}
<p>Logged in as {{current_user.username}} | <a href="/logout">Logout</a></p>

<h2>Add Listing</h2>
<form method="post" action="/add">
Game: <input name="game"><br>
Amount: <input name="amount"><br>
Price: <input name="price"><br>
Contact: <input name="contact"><br>
<button>Add</button>
</form>
{% else %}
<a href="/login">Login</a> | <a href="/register">Register</a>
{% endif %}

<h2>Listings</h2>
{% for item in items %}
<div style="border:1px solid black; margin:10px; padding:10px;">
<b>{{item.game}}</b><br>
Amount: {{item.amount}}<br>
Price: {{item.price}}<br>
Contact: {{item.contact}}
</div>
{% endfor %}
"""

@app.route('/')
def home():
    items = Item.query.all()
    return render_template_string(HTML, items=items)

@app.route('/add', methods=['POST'])
@login_required
def add():
    item = Item(
        game=request.form['game'],
        amount=request.form['amount'],
        price=request.form['price'],
        contact=request.form['contact'],
        user_id=current_user.id
    )
    db.session.add(item)
    db.session.commit()
    return redirect('/')

@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        user = User(username=request.form['username'], password=request.form['password'])
        db.session.add(user)
        db.session.commit()
        return redirect('/login')
    return '''<form method="post">Username:<input name="username"><br>Password:<input name="password"><br><button>Register</button></form>'''

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(username=request.form['username'], password=request.form['password']).first()
        if user:
            login_user(user)
            return redirect('/')
    return '''<form method="post">Username:<input name="username"><br>Password:<input name="password"><br><button>Login</button></form>'''

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect('/')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
from flask import Flask, render_template_string, request, redirect
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret123'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///nerwys.db'

db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(100))

class Item(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    game = db.Column(db.String(100))
    amount = db.Column(db.String(100))
    price = db.Column(db.String(100))
    contact = db.Column(db.String(100))

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route("/")
def home():
    items = Item.query.all()
    return "<h1>Nerwys Shop працює 🚀</h1>"

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(host="0.0.0.0", port=5000)

