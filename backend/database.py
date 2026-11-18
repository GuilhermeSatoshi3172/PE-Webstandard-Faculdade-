
import os
from pathlib import Path

import mysql.connector
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")


def conectar():
    host = os.getenv("DB_HOST")
    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")
    database = os.getenv("DB_NAME")
    port = os.getenv("DB_PORT", "3306")

    missing = [
        name
        for name, value in (
            ("DB_HOST", host),
            ("DB_USER", user),
            ("DB_PASSWORD", password),
            ("DB_NAME", database),
        )
        if not value
    ]
    if missing:
        raise RuntimeError(
            "Variáveis obrigatórias não definidas: " + ", ".join(missing)
        )

    try:
        port_number = int(port)
    except ValueError as error:
        raise RuntimeError("DB_PORT deve ser um número inteiro.") from error

    return mysql.connector.connect(
        host=host,
        port=port_number,
        user=user,
        password=password,
        database=database,
    )

