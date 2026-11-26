from flask import Flask, send_from_directory, jsonify, request

import firebase_admin
from firebase_admin import credentials, auth


# --------------------------------------------------
# FLASK APP
# --------------------------------------------------

app = Flask(
    __name__,
    static_folder="frontend",
    static_url_path=""
)


# --------------------------------------------------
# FIREBASE ADMIN
# --------------------------------------------------

if not firebase_admin._apps:

    cred = credentials.Certificate(
        "serviceAccountKey.json"
    )

    firebase_admin.initialize_app(cred)


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

@app.route("/")
def home():

    return send_from_directory(
        "frontend",
        "index.html"
    )


# --------------------------------------------------
# CHECK WHETHER EMAIL IS REGISTERED
# --------------------------------------------------

@app.route("/check-email", methods=["POST"])
def check_email():

    try:

        data = request.get_json()

        email = data.get("email", "").strip().lower()


        if not email:

            return jsonify({
                "exists": False
            })


        try:

            user = auth.get_user_by_email(email)

            return jsonify({
                "exists": True
            })


        except firebase_admin.auth.UserNotFoundError:

            return jsonify({
                "exists": False
            })


    except Exception as e:

        print("Check email error:", e)

        return jsonify({
            "error": "Unable to check email"
        }), 500


# --------------------------------------------------
# FRONTEND FILES
# --------------------------------------------------

@app.route("/<path:filename>")
def frontend_files(filename):

    return send_from_directory(
        "frontend",
        filename
    )


# --------------------------------------------------
# START SERVER
# --------------------------------------------------

if __name__ == "__main__":

    print(
        "BloodLink starting at "
        "http://127.0.0.1:5000"
    )

    app.run(debug=True)