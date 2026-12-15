import psycopg2


def connect(user, password, host, port, dbname):
    try:
        connection = psycopg2.connect(user=user, password=password, host=host, port=port, dbname=dbname)

        return connection
    except psycopg2.Error as e:
        print(f"Failed to connect: {e}")
        return None
