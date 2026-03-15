from flask import Blueprint, render_template, request, redirect, session
from flask import current_app as app
import bcrypt

auth = Blueprint("auth", __name__)

mysql = None

def init_mysql(mysql_instance):
    global mysql
    mysql = mysql_instance

@auth.route("/")
def home():
    return redirect("/login")

@auth.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        cur = mysql.connection.cursor()

        cur.execute("SELECT * FROM users WHERE username=%s",(username,))

        user = cur.fetchone()

        cur.close()

        if user:
            stored_pass = user[4]

            if bcrypt.checkpw(password.encode(), stored_pass.encode()):
                session["user_id"] = user[0]
                session["username"] = user[1]

                return redirect("/dashboard")
            
            else:
                return "Wrong Password"
        else:
            return "User not found"
    return render_template("login.html")

@auth.route("/signup", methods=["GET","POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        fullname = request.form["fullname"]
        email = request.form["email"]
        password = request.form["password"]

        hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

        cur = mysql.connection.cursor()

        cur.execute(
            "INSERT INTO users(username, fullname, email, password_hash) VALUES(%s,%s,%s,%s)",username, fullname,email,hashed
        )

        mysql.connection.commit()

        cur.close()

        return redirect("/login")
    return render_template("signup.html")

@auth.route("/dashboard")
def dashboard():
    # if "user_id" not in session:
    #     return redirect("/login")
    return render_template("dashboard.html")