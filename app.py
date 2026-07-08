from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")

    if username == "admin" and password == "password":
        return "<h2>ログイン成功！</h2>"
    else:
        return "<h2>ユーザー名またはパスワードが違います。</h2>"

if __name__ == "__main__":
    app.run(debug=True)