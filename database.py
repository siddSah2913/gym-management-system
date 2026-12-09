import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent

DATABASE_FOLDER = PROJECT_ROOT / "gym_records"

DATABASE_FILE = DATABASE_FOLDER / "gym_management.db"

def get_connection():
    DATABASE_FOLDER.mkdir(exist_ok=True)
    connection = sqlite3.connect(DATABASE_FILE)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection

def create_tables():
    connection = get_connection()
    try:
        connection.executescript("""
        CREATE TABLE IF NOT EXISTS members(
            member_id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            phone_number TEXT NOT NULL UNIQUE,
            email TEXT UNIQUE,
            JOINED_DATE TEXT NOT NULL,
            STATUS TEXT NOT NULL DEFAULT 'active'
                CHECK(STATUS IN ('active', 'inactive'))
        );
        CREATE TABLE IF NOT EXISTS trainers (
            trainer_id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            phone TEXT NOT NULL,
            specialization TEXT NOT NULL,
            hire_date TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'active'
                CHECK(status IN ('active', 'inactive'))
        );
        CREATE TABLE IF NOT EXISTS membership_plans (
            plan_id INTEGER PRIMARY KEY AUTOINCREMENT,
            plan_name TEXT NOT NULL UNIQUE,
            duration_days INTEGER NOT NULL
                CHECK(duration_days > 0),
            price REAL NOT NULL
                CHECK(price >= 0)
        );

        CREATE TABLE IF NOT EXISTS subscriptions (
            subscription_id INTEGER PRIMARY KEY AUTOINCREMENT,
            member_id INTEGER NOT NULL,
            plan_id INTEGER NOT NULL,
            trainer_id INTEGER,
            start_date TEXT NOT NULL,
            end_date TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'active'
                CHECK(status IN ('active', 'expired', 'cancelled')),

            CHECK(end_date >= start_date),

            FOREIGN KEY (member_id)
                REFERENCES members(member_id)
                ON DELETE RESTRICT,

            FOREIGN KEY (plan_id)
                REFERENCES membership_plans(plan_id)
                ON DELETE RESTRICT,

            FOREIGN KEY (trainer_id)
                REFERENCES trainers(trainer_id)
                ON DELETE SET NULL
        );

        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            role TEXT NOT NULL
                CHECK(role IN ('admin', 'receptionist', 'trainer')),
            trainer_id INTEGER UNIQUE,

            CHECK(
                (role = 'trainer' AND trainer_id IS NOT NULL)
                OR
                (role IN ('admin', 'receptionist') AND trainer_id IS NULL)
            ),

            FOREIGN KEY (trainer_id)
                REFERENCES trainers(trainer_id)
                ON DELETE RESTRICT
        );

        CREATE TABLE IF NOT EXISTS payments (
            payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            subscription_id INTEGER NOT NULL,
            amount REAL NOT NULL CHECK(amount > 0),
            payment_date TEXT NOT NULL,

            payment_method TEXT NOT NULL
                CHECK(payment_method IN
                ('cash', 'card', 'bank_transfer', 'mobile_wallet')),

            payment_status TEXT NOT NULL DEFAULT 'paid'
                CHECK(payment_status IN
                ('paid', 'pending', 'refunded')),

            recorded_by INTEGER NOT NULL,

            FOREIGN KEY (subscription_id)
                REFERENCES subscriptions(subscription_id)
                ON DELETE RESTRICT,

            FOREIGN KEY (recorded_by)
                REFERENCES users(user_id)
                ON DELETE RESTRICT
        ); """)

        connection.commit()

    finally:
        connection.close()
