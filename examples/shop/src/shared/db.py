import os, psycopg2
def get_conn():
    return psycopg2.connect(os.environ["DATABASE_URL"])
