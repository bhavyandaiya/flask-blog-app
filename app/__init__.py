from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager

app = Flask(__name__)

# set up a secret key - to protect against CSRF attacks
app.config['SECRET_KEY'] = 'a5f36273dfe4d6d013c704aecb68fc47' # created using secrets.token_hex(16) in the python module in CLI

# initialte the URI for the db
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'     # /// => relative path
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'
login_manager.login_message_category = 'info'       # color of the message -> blue

from app import routes