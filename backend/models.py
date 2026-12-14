import hashlib
from database import connect


def products(config):
    db = connect(config)
    with db.cursor() as cur:
        cur.execute("SELECT id,name,category,price,stock,requires_rx,emoji,image FROM products ORDER BY id")
        result = cur.fetchall()
    db.close()
    return result


def place_order(config, data, user_id=None):
    items = data.get("items", [])
    if not items:
        raise ValueError("Your cart is empty")
    if not all(isinstance(item.get("id"), int) and isinstance(item.get("qty"), int) and 1 <= item["qty"] <= 999 for item in items):
        raise ValueError("Invalid cart contents")
    db = connect(config)
    try:
        ids = sorted({item["id"] for item in items})
        with db.cursor() as cur:
            placeholders = ",".join(["%s"] * len(ids))
            cur.execute("SELECT id,name,price,stock FROM products WHERE id IN (" + placeholders + ") ORDER BY id FOR UPDATE", ids)
            rows = {row["id"]: row for row in cur.fetchall()}
            total = 0
            checked = []
            for item in items:
                row = rows.get(item["id"])
                if not row:
                    raise ValueError("Product not found")
                if item["qty"] > row["stock"]:
                    raise ValueError("Only %s left of %s" % (row["stock"], row["name"]))
                total += row["price"] * item["qty"]
                checked.append((row, item["qty"]))
            customer = data.get("customer", {})
            name, phone, address = (str(customer.get(k, "")).strip() for k in ("name", "phone", "address"))
            payment = str(data.get("payment", "")).strip()
            if not name or not phone or not address or payment not in ("Pay on delivery", "Card demo", "Bank transfer demo"):
                raise ValueError("Complete all delivery and payment details")
            total += int(config["delivery_fee"])
            cur.execute("INSERT INTO orders (user_id,name,phone,address,payment,total) VALUES (%s,%s,%s,%s,%s,%s)",
                        (user_id, name[:120], phone[:40], address[:255], payment, total))
            order_id = cur.lastrowid
            for row, qty in checked:
                cur.execute("INSERT INTO order_items (order_id,product_id,qty,price) VALUES (%s,%s,%s,%s)",
                            (order_id, row["id"], qty, row["price"]))
                cur.execute("UPDATE products SET stock=stock-%s WHERE id=%s", (qty, row["id"]))
                cur.execute("INSERT INTO stock_log (product_id,change_qty,reason) VALUES (%s,%s,%s)",
                            (row["id"], -qty, "Order #%s" % order_id))
        db.commit()
        return {"id": order_id, "total": total}
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def admin_orders(config):
    db = connect(config)
    with db.cursor() as cur:
        cur.execute("SELECT id,name,phone,address,payment,total,status,created FROM orders ORDER BY created DESC")
        result = cur.fetchall()
    db.close()
    return result


def user_orders(config, user_id):
    db = connect(config)
    with db.cursor() as cur:
        cur.execute("""SELECT id,total,status,created,address,payment
                      FROM orders WHERE user_id=%s ORDER BY created DESC""", (user_id,))
        orders = cur.fetchall()
        for order in orders:
            cur.execute("""SELECT p.name, oi.qty, oi.price
                          FROM order_items oi JOIN products p ON p.id=oi.product_id
                          WHERE oi.order_id=%s ORDER BY p.name""", (order["id"],))
            order["items"] = cur.fetchall()
    db.close()
    return orders


def stock_log(config):
    db = connect(config)
    with db.cursor() as cur:
        cur.execute("""SELECT l.id,l.product_id,p.name,l.change_qty,l.reason,l.created
                      FROM stock_log l JOIN products p ON p.id=l.product_id ORDER BY l.created DESC""")
        result = cur.fetchall()
    db.close()
    return result


def add_product(config, data):
    required = ("name", "category", "price", "stock")
    if any(not str(data.get(key, "")).strip() for key in required):
        raise ValueError("Name, category, price and stock are required")
    db = connect(config)
    with db.cursor() as cur:
        cur.execute("""INSERT INTO products (name,category,price,stock,requires_rx,emoji,image)
                       VALUES (%s,%s,%s,%s,%s,%s,%s)""",
                    (str(data["name"])[:120], str(data["category"])[:60], int(data["price"]),
                     int(data["stock"]), int(bool(data.get("requires_rx"))), str(data.get("emoji", "💊"))[:8],
                     str(data.get("image", ""))[:120] or None))
        product_id = cur.lastrowid
        if int(data["stock"]) > 0:
            cur.execute("INSERT INTO stock_log (product_id,change_qty,reason) VALUES (%s,%s,'New product')",
                        (product_id, int(data["stock"])))
    db.commit()
    db.close()
    return product_id


def restock(config, product_id, quantity):
    if quantity <= 0:
        raise ValueError("Quantity must be positive")
    db = connect(config)
    with db.cursor() as cur:
        cur.execute("UPDATE products SET stock=stock+%s WHERE id=%s", (quantity, product_id))
        if cur.rowcount != 1:
            raise ValueError("Product not found")
        cur.execute("INSERT INTO stock_log (product_id,change_qty,reason) VALUES (%s,%s,'Restock')", (product_id, quantity))
    db.commit()
    db.close()


def update_status(config, order_id, status):
    if status not in ("Pending", "Shipped", "Delivered", "Cancelled"):
        raise ValueError("Invalid status")
    db = connect(config)
    with db.cursor() as cur:
        cur.execute("UPDATE orders SET status=%s WHERE id=%s", (status, order_id))
        if cur.rowcount != 1:
            raise ValueError("Order not found")
    db.commit()
    db.close()


def register_user(config, name, email, password):
    if not name.strip() or "@" not in email or len(password) < 6:
        raise ValueError("Enter a name, valid email, and password of at least 6 characters")
    db = connect(config)
    try:
        with db.cursor() as cur:
            cur.execute("INSERT INTO users (name,email,password_hash) VALUES (%s,%s,%s)",
                        (name.strip()[:120], email.strip().lower()[:160], hashlib.sha256(password.encode()).hexdigest()))
            user_id = cur.lastrowid
        db.commit()
        return {"id": user_id, "name": name.strip()[:120], "email": email.strip().lower()[:160]}
    except Exception as exc:
        db.rollback()
        if "Duplicate entry" in str(exc):
            raise ValueError("An account with that email already exists")
        raise
    finally:
        db.close()


def authenticate_user(config, email, password):
    db = connect(config)
    with db.cursor() as cur:
        cur.execute("SELECT id,name,email,password_hash FROM users WHERE email=%s", (email.strip().lower(),))
        user = cur.fetchone()
    db.close()
    if not user or user["password_hash"] != hashlib.sha256(password.encode()).hexdigest():
        raise ValueError("Incorrect email or password")
    user.pop("password_hash")
    return user


def add_prescription(config, filename, user_id=None):
    safe_name = filename.replace("\\", "/").split("/")[-1].strip()
    if not safe_name or len(safe_name) > 180:
        raise ValueError("Choose a valid prescription file")
    db = connect(config)
    with db.cursor() as cur:
        cur.execute("INSERT INTO prescriptions (user_id,filename) VALUES (%s,%s)", (user_id, safe_name))
        prescription_id = cur.lastrowid
    db.commit()
    db.close()
    return prescription_id


def admin_prescriptions(config):
    db = connect(config)
    with db.cursor() as cur:
        cur.execute("""SELECT p.id,p.filename,p.status,p.created,u.name,u.email
                      FROM prescriptions p LEFT JOIN users u ON u.id=p.user_id
                      ORDER BY p.created DESC""")
        result = cur.fetchall()
    db.close()
    return result


def update_prescription_status(config, prescription_id, status):
    if status not in ("Pending", "Verified", "Rejected"):
        raise ValueError("Invalid prescription status")
    db = connect(config)
    with db.cursor() as cur:
        cur.execute("UPDATE prescriptions SET status=%s WHERE id=%s", (status, prescription_id))
        if cur.rowcount != 1:
            raise ValueError("Prescription not found")
    db.commit()
    db.close()
