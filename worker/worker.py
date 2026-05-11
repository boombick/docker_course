import os
import time

import psycopg2


def get_db_connection():
    return psycopg2.connect(
        host=os.environ["POSTGRES_HOST"],
        port=os.environ["POSTGRES_PORT"],
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
    )


def process_orders():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT id FROM orders WHERE status = 'pending'")
    pending = cur.fetchall()

    for row in pending:
        order_id = row[0]
        print(f"Processing order {order_id}...")
        time.sleep(2)
        cur.execute("UPDATE orders SET status = 'completed' WHERE id = %s", (order_id,))
        conn.commit()
        print(f"Order {order_id} completed")

    cur.close()
    conn.close()


if __name__ == "__main__":
    print("Worker started")
    while True:
        try:
            process_orders()
        except Exception as e:
            print(f"Error: {e}")
        time.sleep(5)
