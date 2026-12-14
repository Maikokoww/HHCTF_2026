from flask import Flask, render_template, request, redirect, session
import time
import secrets
import uuid

app = Flask(__name__)

# Secret utilisé pour signer les sessions Flask
app.secret_key = secrets.token_hex(32)

# ============================================================
# CTF CONFIGURATION
# ============================================================

FLAG = "HHCTF{r4c3_c0nd1t10n_w1n}" # A modifier pour la Suede

COUPON_CODE = "WELCOME2026"
COUPON_VALUE = 100
WINNING_CREDITS = 200

# ============================================================
# USERS
# ============================================================

USERS = {
    "alice": {
        "password": "wonderland"
    }
}

# ============================================================
# GAME STATE
# ============================================================

# Chaque joueur possède son propre game_id.
#
# Exemple :
#
# GAMES = {
#     "abc123": {
#         "credits": 100,
#         "coupon_used": True,
#         "won": False
#     },
#
#     "def456": {
#         "credits": 0,
#         "coupon_used": False,
#         "won": False
#     }
# }
#
# IMPORTANT :
# Ceci est volontairement stocké en mémoire pour le CTF.

GAMES = {}


def get_game():
    """
    Retourne l'état du jeu associé à la session actuelle.
    """

    game_id = session.get("game_id")

    # Si aucune partie n'existe encore
    if not game_id:

        game_id = str(uuid.uuid4())

        session["game_id"] = game_id

    # Création d'une nouvelle partie
    if game_id not in GAMES:

        GAMES[game_id] = {
            "credits": 0,
            "coupon_used": False,
            "won": False
        }

    return GAMES[game_id]


# ============================================================
# HOME
# ============================================================

@app.route("/")
def index():

    if "username" not in session:
        return redirect("/login")

    return redirect("/dashboard")


# ============================================================
# LOGIN
# ============================================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        user = USERS.get(username)

        if user and user["password"] == password:

            session["username"] = username

            # Nouvelle instance du challenge
            session["game_id"] = str(uuid.uuid4())

            return redirect("/dashboard")

        return render_template(
            "login.html",
            error="Invalid credentials"
        )

    return render_template("login.html")


# ============================================================
# LOGOUT
# ============================================================

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/login")


# ============================================================
# RESET
# ============================================================

@app.route("/reset")
def reset():

    if "username" not in session:
        return redirect("/login")

    # Création d'une nouvelle instance
    session["game_id"] = str(uuid.uuid4())

    return redirect("/dashboard")


# ============================================================
# DASHBOARD
# ============================================================

@app.route("/dashboard")
def dashboard():

    if "username" not in session:
        return redirect("/login")

    game = get_game()

    coupon = {
        "code": COUPON_CODE,
        "value": COUPON_VALUE,
        "used": game["coupon_used"]
    }

    return render_template(
        "dashboard.html",

        username=session["username"],

        credits=game["credits"],

        coupon=coupon,

        won=game["won"],

        flag=FLAG,

        game_id=session["game_id"]
    )


# ============================================================
# VULNERABLE ENDPOINT
# ============================================================

@app.route("/redeem", methods=["POST"])
def redeem():

    if "username" not in session:
        return "Unauthorized", 401

    game = get_game()

    # --------------------------------------------------------
    # INTENTIONALLY VULNERABLE
    # --------------------------------------------------------

    if game["coupon_used"]:

        return render_template(
            "dashboard.html",

            username=session["username"],

            credits=game["credits"],

            coupon={
                "code": COUPON_CODE,
                "value": COUPON_VALUE,
                "used": True
            },

            won=game["won"],

            flag=FLAG,

            game_id=session["game_id"],

            message="Coupon already used."
        )

    # --------------------------------------------------------
    # RACE CONDITION WINDOW
    # --------------------------------------------------------

    # Simule une opération lente :
    #
    # database query
    # API request
    # transaction
    # etc.

    time.sleep(0.05)

    # --------------------------------------------------------
    # TOO LATE
    # --------------------------------------------------------

    game["coupon_used"] = True

    game["credits"] += COUPON_VALUE

    # --------------------------------------------------------
    # WIN CONDITION
    # --------------------------------------------------------

    if game["credits"] >= WINNING_CREDITS:

        game["won"] = True

    return render_template(
        "dashboard.html",

        username=session["username"],

        credits=game["credits"],

        coupon={
            "code": COUPON_CODE,
            "value": COUPON_VALUE,
            "used": True
        },

        won=game["won"],

        flag=FLAG,

        game_id=session["game_id"],

        message="Coupon successfully redeemed!"
    )


# ============================================================
# DEBUG / TEST ENDPOINT
# ============================================================

@app.route("/status")
def status():

    if "username" not in session:
        return "Unauthorized", 401

    game = get_game()

    return {
        "game_id": session["game_id"],
        "credits": game["credits"],
        "coupon_used": game["coupon_used"],
        "won": game["won"]
    }


# ============================================================
# SERVER
# ============================================================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,

        # Important pour permettre les requêtes concurrentes
        threaded=True,

        debug=False
    )
