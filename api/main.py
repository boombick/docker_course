import os

import psycopg2
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


def get_db_connection():
    return psycopg2.connect(
        host=os.environ["POSTGRES_HOST"],
        port=os.environ["POSTGRES_PORT"],
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
    )


@app.on_event("startup")
def startup():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id SERIAL PRIMARY KEY,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            status VARCHAR(20) DEFAULT 'pending'
        )
    """)
    conn.commit()
    cur.close()
    conn.close()


PRODUCTS = [
    {"id": 1, "name": "Docker for Beginners", "price": 29.99},
    {"id": 2, "name": "Kubernetes in Action", "price": 39.99},
    {"id": 3, "name": "Cloud Native Patterns", "price": 34.99},
    {"id": 4, "name": "DevOps Handbook", "price": 44.99},
]


class OrderCreate(BaseModel):
    product_id: int
    quantity: int


@app.get("/products")
def get_products():
    return PRODUCTS


@app.get("/products/{product_id}")
def get_product(product_id: int):
    for p in PRODUCTS:
        if p["id"] == product_id:
            return p
    raise HTTPException(status_code=404, detail="Product not found")


@app.post("/orders")
def create_order(order: OrderCreate):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO orders (product_id, quantity, status) VALUES (%s, %s, 'pending') RETURNING id",
        (order.product_id, order.quantity),
    )
    order_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return {"id": order_id, "product_id": order.product_id, "quantity": order.quantity, "status": "pending"}


@app.get("/orders")
def get_orders():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, product_id, quantity, status FROM orders")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return [{"id": r[0], "product_id": r[1], "quantity": r[2], "status": r[3]} for r in rows]


@app.get("/orders/{order_id}")
def get_order(order_id: int):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, product_id, quantity, status FROM orders WHERE id = %s", (order_id,))
    row = cur.fetchone()
    cur.close()
    conn.close()
    if row is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return {"id": row[0], "product_id": row[1], "quantity": row[2], "status": row[3]}


@app.get("/health")
def health():
    return {"status": "ok"}
