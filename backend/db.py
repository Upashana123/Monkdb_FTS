
import psycopg2

def get_connection():
    return psycopg2.connect(
        host="/var/run/postgresql",   # socket directory
        port=5433,                    # your postgres port
        user="misti",
        password="misti",
        dbname="monkdb"
    )