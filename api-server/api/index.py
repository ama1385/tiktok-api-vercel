from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    # فكّر أن السكربت جالس يرسل user/pass هنا
    data = request.json or request.form
    username = data.get("username", "")
    password = data.get("password", "")

    # 👇 التحقق الوهمي (غير حقيقي، للتجربة)
    if username == "deman" and password == "123456":
        return jsonify({"login_info": {"user": username}})
    else:
        return jsonify({"error": "invalid login"}), 401
