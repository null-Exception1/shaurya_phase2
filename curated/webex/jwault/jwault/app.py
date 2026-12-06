import os
import secrets
import threading
import time
from datetime import datetime, timedelta, timezone

import jwt
from flask import Flask, make_response, redirect, render_template, request, url_for

ROOT = os.path.dirname(os.path.abspath(__file__))
STATIC = os.path.join(ROOT, "static")
KEY_FILE = os.path.join(STATIC, "vault.key")
SCHEDULE_FILE = os.path.join(STATIC, "vault.schedule")

TOKEN_TTL = 60 * 60
FLAG = os.environ.get("FLAG", "nite{open_sesame}")
IST = timezone(timedelta(hours=5, minutes=30), "IST")

os.makedirs(STATIC, exist_ok=True)

if not os.path.exists(KEY_FILE):
    with open(KEY_FILE, "w") as fh:
        fh.write(secrets.token_hex(32))

with open(KEY_FILE) as fh:
    JWT_SECRET = fh.read().strip()


def to_timestamp(value):
    if value.isdigit():
        return int(value)
    return int(datetime.fromisoformat(value.replace("Z", "+00:00")).timestamp())


CONFIGURED_OPEN = os.environ.get("VAULT_OPENS_AT", "").strip()


def new_open_time():
    opening = datetime.now(IST) + timedelta(days=3 + secrets.randbelow(8))
    opening = opening.replace(
        hour=secrets.randbelow(24),
        minute=secrets.randbelow(60),
        second=0,
        microsecond=0,
    )
    return int(opening.timestamp())


def store_open_time(stamp):
    try:
        with open(SCHEDULE_FILE, "w") as fh:
            fh.write(str(stamp))
    except OSError:
        pass


def pick_open_time():
    if CONFIGURED_OPEN:
        return to_timestamp(CONFIGURED_OPEN)

    if os.path.exists(SCHEDULE_FILE):
        try:
            with open(SCHEDULE_FILE) as fh:
                stamp = int(fh.read().strip())
            if stamp > time.time() + TOKEN_TTL:
                return stamp
        except (OSError, ValueError):
            pass

    stamp = new_open_time()
    store_open_time(stamp)
    return stamp


OPENS_AT = pick_open_time()
SCHEDULE_LOCK = threading.Lock()


def current_open_time():
    global OPENS_AT

    if CONFIGURED_OPEN:
        return OPENS_AT

    with SCHEDULE_LOCK:
        if OPENS_AT <= time.time() + TOKEN_TTL:
            OPENS_AT = new_open_time()
            store_open_time(OPENS_AT)
        return OPENS_AT


def local_time(stamp):
    return datetime.fromtimestamp(stamp, IST).strftime("%Y-%m-%d %H:%M IST")


def iso_time(stamp):
    return datetime.fromtimestamp(stamp, IST).isoformat(timespec="seconds")


def issue_token(user):
    now = int(time.time())
    payload = {"sub": user, "iat": now, "exp": now + TOKEN_TTL}
    return jwt.encode(payload, JWT_SECRET, algorithm="HS256")


def token_payload():
    token = request.cookies.get("token")
    if not token:
        return None

    try:
        return jwt.decode(
            token,
            JWT_SECRET,
            algorithms=["HS256"],
            options={"require": ["sub", "exp"]},
        )
    except jwt.PyJWTError:
        return None


app = Flask(__name__)


def render_login(error=None, status=200):
    return render_template("login.html", error=error), status


@app.get("/")
def login():
    return render_login()


@app.post("/login")
def do_login():
    user = request.form.get("username", "").strip()

    if not user:
        return render_login("Username required.", 400)

    if user.lower() == "admin":
        return render_login("Admin sign-in is disabled.", 403)

    response = make_response(redirect(url_for("vault")))
    response.set_cookie("token", issue_token(user), httponly=True, samesite="Lax")
    return response


@app.get("/vault")
def vault():
    payload = token_payload()
    if payload is None:
        return redirect(url_for("login"))

    try:
        expires = int(payload["exp"])
    except (TypeError, ValueError):
        return redirect(url_for("login"))

    user = payload["sub"]
    if not isinstance(user, str):
        return redirect(url_for("login"))

    opens_at = current_open_time()
    admin = user == "admin"
    covers_open = expires >= opens_at
    opened = admin and covers_open

    return render_template(
        "vault.html",
        username=user,
        is_admin=admin,
        covers_open=covers_open,
        opened=opened,
        opens_at=local_time(opens_at),
        opens_at_iso=iso_time(opens_at),
        flag=FLAG if opened else None,
    )


@app.get("/logout")
def logout():
    response = make_response(redirect(url_for("login")))
    response.delete_cookie("token")
    return response


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
