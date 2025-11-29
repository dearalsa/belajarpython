import psycopg2

def get_db():
    return psycopg2.connect(
        database="belajarpython",
        user="postgres",
        password="sabilpostgres101208",
        host="localhost",
        port="5432"
    )
