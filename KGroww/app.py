from flask import Flask
from flask_mysqldb import MySQL
import config
import os

from modules.auth_routes import auth, init_mysql
from modules.api_client import api
from modules.chatbot_routes import chatbot

app = Flask(__name__)

app.secret_key = config.SECRET_KEY

app.config['MYSQL_HOST'] = config.MYSQL_HOST
app.config['MYSQL_USER'] = config.MYSQL_USER
app.config['MYSQL_PASSWORD'] = config.MYSQL_PASSWORD
app.config['MYSQL_DB'] = config.MYSQL_DB

app.config["UPLOAD_FOLDER"] = "uploads"

os.makedirs("uploads", exist_ok=True)

mysql = MySQL(app)

init_mysql(mysql)

app.register_blueprint(auth)
app.register_blueprint(api)
app.register_blueprint(chatbot)

if __name__ == "__main__":
    app.run(debug=True)