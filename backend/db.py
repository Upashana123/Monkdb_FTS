import psycopg2

def get_connection():
    return psycopg2.connect(
        host="monkdb",
        port=4200,
        database="monkdb",
        user="misti",
        password="misti"
    )
