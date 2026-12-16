import sqlite3
import bcrypt

from pathlib import Path
from contextlib import closing


BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "users.db"


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    return conn


def init_db():
    with closing(get_connection()) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                role TEXT NOT NULL DEFAULT 'employee'
                    CHECK(role IN ('admin', 'employee')),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.commit()


def hash_password(password):
    return bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")


def verify_password(password, password_hash):
    if len(password.encode("utf-8")) > 72:
        return False

    return bcrypt.checkpw(
        password.encode("utf-8"),
        password_hash.encode("utf-8")
    )


def create_user(username, email, password, role):
    init_db()

    username = username.strip().lower()
    email = email.strip().lower()

    if not username or not email:
        return False, "Username and email are required."

    if len(password) < 8:
        return False, "Password must have at least 8 characters."

    if len(password.encode("utf-8")) > 72:
        return False, "Password is too long."

    if role not in ("admin", "employee"):
        return False, "Invalid user role."

    password_hash = hash_password(password)

    try:
        with closing(get_connection()) as conn:
            conn.execute("""
                INSERT INTO users
                (username, email, password_hash, role)
                VALUES (?, ?, ?, ?)
            """, (username, email, password_hash, role))

            conn.commit()

        return True, "User registered successfully."

    except sqlite3.IntegrityError:
        return False, "Username or email already exists."


def register_user(username, email, password):
    return create_user(
        username, email, password, "employee"
    )


def login_user(username, password):
    init_db()

    with closing(get_connection()) as conn:
        user = conn.execute("""
            SELECT * FROM users
            WHERE username = ?
        """, (username.strip().lower(),)).fetchone()

    if user is None:
        return None

    if not verify_password(
        password, user["password_hash"]
    ):
        return None

    return {
        "id": user["id"],
        "username": user["username"],
        "email": user["email"],
        "role": user["role"]
    }


def is_admin(user):
    return bool(user and user.get("role") == "admin")
