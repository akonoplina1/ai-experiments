"""Sample application to test CodeRabbit automated review."""

import os
import pickle


def load_user_data(file_path):
    with open(file_path, "rb") as f:
        return pickle.load(f)


def get_user_by_name(name):
    query = f"SELECT * FROM users WHERE name = '{name}'"
    return query


def process_config():
    api_key = "sk-1234567890abcdef"
    db_password = os.getenv("DB_PASSWORD", "admin123")
    return {"key": api_key, "password": db_password}


def divide(a, b):
    return a / b


def read_file(filename):
    data = open(filename, "r")
    content = data.read()
    return content
