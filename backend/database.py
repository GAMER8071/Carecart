import sys
import pymysql
from pymysql.cursors import DictCursor


def connect(config, database=True):
    settings = config["db"].copy()
    database_name = settings.pop("name", None)
    if database:
        settings["database"] = database_name
    return pymysql.connect(cursorclass=DictCursor, autocommit=False, **settings)


def init_db(config):
    try:
        server = connect(config, False)
        with server.cursor() as cur:
            cur.execute("CREATE DATABASE IF NOT EXISTS `%s` CHARACTER SET utf8mb4" % config["db"]["name"].replace("`", ""))
        server.commit()
        server.close()
        db = connect(config)
        with db.cursor() as cur:
            cur.execute("""CREATE TABLE IF NOT EXISTS products (
                id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(120) NOT NULL,
                category VARCHAR(60) NOT NULL, price INT NOT NULL, stock INT NOT NULL DEFAULT 0,
                requires_rx TINYINT(1) NOT NULL DEFAULT 0, emoji VARCHAR(8) NOT NULL,
                image VARCHAR(120) NULL, INDEX(category)) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4""")
            cur.execute("""CREATE TABLE IF NOT EXISTS orders (
                id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(120) NOT NULL, phone VARCHAR(40) NOT NULL,
                address VARCHAR(255) NOT NULL, payment VARCHAR(30) NOT NULL, total INT NOT NULL,
                status VARCHAR(20) NOT NULL DEFAULT 'Pending', created TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                INDEX(status)) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4""")
            cur.execute("""CREATE TABLE IF NOT EXISTS order_items (
                order_id INT NOT NULL, product_id INT NOT NULL, qty INT NOT NULL, price INT NOT NULL,
                PRIMARY KEY(order_id, product_id), FOREIGN KEY(order_id) REFERENCES orders(id) ON DELETE CASCADE,
                FOREIGN KEY(product_id) REFERENCES products(id)) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4""")
            cur.execute("""CREATE TABLE IF NOT EXISTS stock_log (
                id INT AUTO_INCREMENT PRIMARY KEY, product_id INT NOT NULL, change_qty INT NOT NULL,
                reason VARCHAR(80) NOT NULL, created TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(product_id) REFERENCES products(id)) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4""")
            cur.execute("CREATE TABLE IF NOT EXISTS meta (k VARCHAR(40) PRIMARY KEY, v VARCHAR(40) NOT NULL) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4")
            cur.execute("""CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(120) NOT NULL,
                email VARCHAR(160) NOT NULL UNIQUE, password_hash CHAR(64) NOT NULL,
                created TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4""")
            cur.execute("""CREATE TABLE IF NOT EXISTS prescriptions (
                id INT AUTO_INCREMENT PRIMARY KEY, user_id INT NULL, order_id INT NULL,
                filename VARCHAR(180) NOT NULL, status VARCHAR(20) NOT NULL DEFAULT 'Pending',
                created TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE SET NULL,
                FOREIGN KEY(order_id) REFERENCES orders(id) ON DELETE SET NULL
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4""")
            cur.execute("""SELECT COUNT(*) AS count FROM information_schema.COLUMNS
                          WHERE TABLE_SCHEMA=%s AND TABLE_NAME='orders' AND COLUMN_NAME='user_id'""",
                        (config["db"]["name"],))
            if cur.fetchone()["count"] == 0:
                cur.execute("ALTER TABLE orders ADD COLUMN user_id INT NULL, ADD INDEX orders_user_id (user_id)")
                cur.execute("ALTER TABLE orders ADD CONSTRAINT orders_user_fk FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL")
            cur.execute("SELECT COUNT(*) AS count FROM products")
            if cur.fetchone()["count"] == 0:
                cur.executemany("""INSERT INTO products
                    (name, category, price, stock, requires_rx, emoji, image)
                    VALUES (%s,%s,%s,%s,%s,%s,%s)""",
                    [(p["name"], p["category"], p["price"], p["stock"], p["requires_rx"], p["emoji"], p.get("image"))
                     for p in config.get("products", [])])
                print("Seeded products from config.json")
            else:
                print("Products already present; skipped seed")
            for product in config.get("products", []):
                cur.execute("UPDATE products SET image=%s WHERE name=%s", (product.get("image"), product["name"]))
            cur.execute("INSERT INTO meta (k, v) VALUES ('schema_version', '1') ON DUPLICATE KEY UPDATE v='1'")
        db.commit()
        db.close()
    except pymysql.MySQLError as exc:
        print("Cannot reach MySQL. Open the XAMPP Control Panel and start the MySQL module, then run again.")
        print("Database detail:", exc)
        sys.exit(1)
