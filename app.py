from __future__ import annotations

from datetime import date, datetime
from pathlib import Path
import sqlite3
import os

from functools import wraps
from flask import Flask, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "data" / "flower_shop.sqlite"


def now_str() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def parse_float(value: str | None) -> float | None:
    if value is None:
        return None
    cleaned = value.strip().replace(",", ".")
    if not cleaned:
        return None
    try:
        return float(cleaned)
    except ValueError:
        return None


def get_db() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db() -> None:
    conn = get_db()
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            full_name TEXT NOT NULL,
            is_admin INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        """
    )
    
    # Schema Migration: Add is_admin if missing from users table
    cursor = conn.cursor()
    cursor.execute("PRAGMA table_info(users)")
    columns = [col['name'] for col in cursor.fetchall()]
    if 'is_admin' not in columns:
        print("Migrating database: Adding is_admin to users table...")
        conn.execute("ALTER TABLE users ADD COLUMN is_admin INTEGER NOT NULL DEFAULT 0")

    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            unit TEXT NOT NULL DEFAULT 'adet',
            min_stock REAL NOT NULL DEFAULT 0,
            price REAL NOT NULL DEFAULT 0,
            active INTEGER NOT NULL DEFAULT 1,
            UNIQUE(name, user_id),
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS stock_movements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            qty REAL NOT NULL,
            type TEXT NOT NULL CHECK (type IN ('purchase','sale','waste','adjustment')),
            note TEXT,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
            FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            total REAL NOT NULL DEFAULT 0,
            note TEXT,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS sale_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sale_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            qty REAL NOT NULL,
            price REAL NOT NULL,
            FOREIGN KEY (sale_id) REFERENCES sales(id) ON DELETE CASCADE,
            FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE RESTRICT
        );
        """
    )
    
    # Create default admin user if no users exist
    existing_users = conn.execute("SELECT COUNT(*) as count FROM users").fetchone()
    if existing_users["count"] == 0:
        admin_password_hash = generate_password_hash("admin123")
        conn.execute(
            "INSERT INTO users (username, password_hash, full_name, is_admin) VALUES (?, ?, ?, ?)",
            ("admin", admin_password_hash, "Administrator", 1)
        )
    else:
        # Ensure the 'admin' user is actually an admin
        conn.execute("UPDATE users SET is_admin = 1 WHERE username = 'admin'")
    
    conn.commit()
    conn.close()


def fetch_products(conn: sqlite3.Connection, user_id: int) -> list[dict]:
    query = """
        SELECT p.id, p.name, p.unit, p.min_stock, p.price, p.active,
               COALESCE(SUM(CASE WHEN sm.type IN ('purchase') THEN sm.qty 
                                WHEN sm.type IN ('sale', 'waste') THEN -sm.qty 
                                ELSE 0 END), 0) AS stock
        FROM products p
        LEFT JOIN stock_movements sm ON p.id = sm.product_id
        WHERE p.user_id = ? AND p.active = 1
        GROUP BY p.id
        ORDER BY p.name ASC
    """
    rows = conn.execute(query, (user_id,)).fetchall()
    return [dict(row) for row in rows]


def fetch_product_options(conn: sqlite3.Connection, user_id: int) -> list[sqlite3.Row]:
    return conn.execute(
        """
        SELECT id, name, unit, price
        FROM products
        WHERE active = 1 AND user_id = ?
        ORDER BY name COLLATE NOCASE
        """,
        (user_id,)
    ).fetchall()


def login_required(f):
    """Decorator to protect routes that require authentication."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("landing"))
        return f(*args, **kwargs)
    return decorated_function


def get_current_user() -> sqlite3.Row | None:
    """Get the currently logged-in user from session."""
    if "user_id" not in session:
        return None
    conn = get_db()
    user = conn.execute(
        "SELECT id, username, full_name, is_admin FROM users WHERE id = ?",
        (session["user_id"],)
    ).fetchone()
    conn.close()
    return user


def admin_required(f):
    """Decorator to protect routes that require admin access."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("landing"))
        
        user = get_current_user()
        if not user or not user["is_admin"]:
            flash("يجب أن تكون مسؤولاً للوصول إلى هذه الصفحة.", "error")
            return redirect(url_for("dashboard"))
        
        return f(*args, **kwargs)
    return decorated_function


app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-me-in-production")
init_db()


@app.route("/landing")
def landing() -> str:
    """Landing page with login and registration forms."""
    if "user_id" in session:
        return redirect(url_for("dashboard"))
    return render_template("landing.html")


@app.post("/login")
def login():
    """Handle login form submission."""
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")
    
    if not username or not password:
        flash("يرجى إدخال اسم المستخدم وكلمة المرور.", "error")
        return redirect(url_for("landing"))
    
    conn = get_db()
    user = conn.execute(
        "SELECT id, username, password_hash, full_name, is_admin FROM users WHERE username = ?",
        (username,)
    ).fetchone()
    conn.close()
    
    if user and check_password_hash(user["password_hash"], password):
        session["user_id"] = user["id"]
        session["username"] = user["username"]
        session["full_name"] = user["full_name"]
        session["is_admin"] = user["is_admin"]
        flash(f"مرحباً {user['full_name']}!", "success")
        return redirect(url_for("dashboard"))
    else:
        flash("اسم المستخدم أو كلمة المرور غير صحيحة.", "error")
        return redirect(url_for("landing"))


@app.route("/logout")
def logout():
    """Clear session and redirect to landing page."""
    session.clear()
    flash("تم تسجيل الخروج بنجاح.", "success")
    return redirect(url_for("landing"))


@app.route("/")
@login_required
def dashboard() -> str:
    user_id = session["user_id"]
    conn = get_db()
    products = fetch_products(conn, user_id)
    low_stock = [p for p in products if p["stock"] <= p["min_stock"]]
    today = date.today().strftime("%Y-%m-%d")

    today_sales_total = (
        conn.execute(
            "SELECT COALESCE(SUM(total), 0) AS total FROM sales WHERE user_id = ? AND DATE(created_at) = ?",
            (user_id, today),
        ).fetchone()["total"]
    )
    today_waste_qty = (
        conn.execute(
            """
            SELECT COALESCE(SUM(qty), 0) AS qty
            FROM stock_movements
            WHERE user_id = ? AND type = 'waste' AND DATE(created_at) = ?
            """,
            (user_id, today),
        ).fetchone()["qty"]
    )

    recent_sales = conn.execute(
        """
        SELECT s.id, s.created_at, s.total,
               COUNT(si.id) AS item_count,
               GROUP_CONCAT(p.name || ' x' || si.qty, ', ') AS items
        FROM sales s
        LEFT JOIN sale_items si ON si.sale_id = s.id
        LEFT JOIN products p ON p.id = si.product_id
        WHERE s.user_id = ?
        GROUP BY s.id
        ORDER BY s.created_at DESC
        LIMIT 5
        """,
        (user_id,)
    ).fetchall()

    recent_waste = conn.execute(
        """
        SELECT sm.id, sm.created_at, sm.qty, sm.note, p.name, p.unit
        FROM stock_movements sm
        JOIN products p ON p.id = sm.product_id
        WHERE sm.user_id = ? AND sm.type = 'waste'
        ORDER BY sm.created_at DESC
        LIMIT 5
        """,
        (user_id,)
    ).fetchall()

    conn.close()
    return render_template(
        "dashboard.html",
        products=products,
        low_stock=low_stock,
        today_sales_total=today_sales_total,
        today_waste_qty=today_waste_qty,
        recent_sales=recent_sales,
        recent_waste=recent_waste,
    )


@app.route("/products")
@login_required
def products() -> str:
    user_id = session["user_id"]
    conn = get_db()
    products_list = fetch_products(conn, user_id)
    conn.close()
    return render_template("products.html", products=products_list)


@app.post("/products/add")
@login_required
def add_product() -> str:
    user_id = session["user_id"]
    name = (request.form.get("name") or "").strip()
    unit = (request.form.get("unit") or "adet").strip() or "adet"
    min_stock = parse_float(request.form.get("min_stock"))
    price = parse_float(request.form.get("price"))

    if not name:
        flash("Urun adi bos olamaz.", "error")
        return redirect(url_for("products"))

    conn = get_db()
    try:
        conn.execute(
            """
            INSERT INTO products (user_id, name, unit, min_stock, price)
            VALUES (?, ?, ?, ?, ?)
            """,
            (user_id, name, unit, min_stock or 0, price or 0),
        )
        conn.commit()
        flash("Urun eklendi.", "success")
    except sqlite3.IntegrityError:
        flash("Bu urun adi zaten mevcut.", "error")
    finally:
        conn.close()

    return redirect(url_for("products"))


@app.post("/products/stock")
@login_required
def add_stock() -> str:
    user_id = session["user_id"]
    product_id = request.form.get("product_id")
    qty = parse_float(request.form.get("qty"))
    move_type = request.form.get("type")
    note = (request.form.get("note") or "").strip()

    if not product_id or qty is None or qty <= 0:
        flash("Urun ve miktar zorunludur.", "error")
        return redirect(url_for("products"))

    if move_type not in {"purchase", "adjustment"}:
        flash("Gecersiz stok hareketi.", "error")
        return redirect(url_for("products"))

    conn = get_db()
    # Verify product ownership
    product = conn.execute(
        "SELECT id FROM products WHERE id = ? AND user_id = ?",
        (product_id, user_id)
    ).fetchone()
    
    if not product:
        conn.close()
        flash("Urun bulunamadi veya yetkiniz yok.", "error")
        return redirect(url_for("products"))

    conn.execute(
        """
        INSERT INTO stock_movements (user_id, product_id, qty, type, note, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (user_id, int(product_id), qty, move_type, note, now_str()),
    )
    conn.commit()
    conn.close()
    flash("Stok guncellendi.", "success")
    return redirect(url_for("products"))


@app.post("/products/delete/<int:product_id>")
@login_required
def delete_product(product_id: int) -> str:
    """Delete a product (soft delete by marking as inactive)."""
    user_id = session["user_id"]
    conn = get_db()
    
    # Verify product ownership
    product = conn.execute(
        "SELECT id, name FROM products WHERE id = ? AND user_id = ?",
        (product_id, user_id)
    ).fetchone()
    
    if not product:
        conn.close()
        flash("Urun bulunamadi veya yetkiniz yok.", "error")
        return redirect(url_for("products"))
    
    # Soft delete: mark as inactive instead of deleting
    # This preserves stock movement history
    conn.execute(
        "UPDATE products SET active = 0 WHERE id = ?",
        (product_id,)
    )
    conn.commit()
    conn.close()
    
    flash(f"Urun '{product['name']}' silindi.", "success")
    return redirect(url_for("products"))



@app.route("/waste", methods=["GET", "POST"])
@login_required
def waste() -> str:
    user_id = session["user_id"]
    conn = get_db()
    if request.method == "POST":
        product_id = request.form.get("product_id")
        qty = parse_float(request.form.get("qty"))
        note = (request.form.get("note") or "").strip()

        if not product_id or qty is None or qty <= 0:
            flash("Urun ve miktar zorunludur.", "error")
            conn.close()
            return redirect(url_for("waste"))

        # Verify product ownership
        product = conn.execute(
            "SELECT id FROM products WHERE id = ? AND user_id = ?",
            (product_id, user_id)
        ).fetchone()

        if not product:
            conn.close()
            flash("Urun bulunamadi veya yetkiniz yok.", "error")
            return redirect(url_for("waste"))

        conn.execute(
            """
            INSERT INTO stock_movements (user_id, product_id, qty, type, note, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (user_id, int(product_id), qty, 'waste', note, now_str()),
        )
        conn.commit()
        flash("Atik kaydi olusturuldu.", "success")
        conn.close()
        return redirect(url_for("waste"))

    products_list = fetch_product_options(conn, user_id)
    waste_list = conn.execute(
        """
        SELECT sm.id, sm.created_at, sm.qty, sm.note, p.name, p.unit
        FROM stock_movements sm
        JOIN products p ON p.id = sm.product_id
        WHERE sm.user_id = ? AND sm.type = 'waste'
        ORDER BY sm.created_at DESC
        LIMIT 50
        """,
        (user_id,)
    ).fetchall()
    conn.close()
    return render_template(
        "waste.html",
        products=products_list,
        waste_list=waste_list,
    )


@app.route("/sales", methods=["GET", "POST"])
@login_required
def sales() -> str:
    user_id = session["user_id"]
    conn = get_db()
    if request.method == "POST":
        product_ids = request.form.getlist("product_id")
        qtys = request.form.getlist("qty")
        prices = request.form.getlist("price")
        note = (request.form.get("note") or "").strip()

        rows: list[tuple[int, float, float]] = []
        for raw_product, raw_qty, raw_price in zip(product_ids, qtys, prices):
            if not raw_product:
                continue
            qty_value = parse_float(raw_qty)
            if qty_value is None or qty_value <= 0:
                continue
            price_value = parse_float(raw_price) or 0
            try:
                product_id = int(raw_product)
                # Verify product ownership
                product = conn.execute(
                    "SELECT id FROM products WHERE id = ? AND user_id = ?",
                    (product_id, user_id)
                ).fetchone()
                if not product:
                    continue
            except ValueError:
                continue
            rows.append((product_id, qty_value, price_value))

        if not rows:
            flash("En az bir satis kalemi ekleyin.", "error")
            conn.close()
            return redirect(url_for("sales"))

        total = sum(qty * price for _, qty, price in rows)
        created_at = now_str()

        cursor = conn.execute(
            "INSERT INTO sales (user_id, created_at, total, note) VALUES (?, ?, ?, ?)",
            (user_id, created_at, total, note),
        )
        sale_id = cursor.lastrowid

        for product_id, qty, price in rows:
            conn.execute(
                """
                INSERT INTO sale_items (sale_id, product_id, qty, price)
                VALUES (?, ?, ?, ?)
                """,
                (sale_id, product_id, qty, price),
            )
            conn.execute(
                """
                INSERT INTO stock_movements (user_id, product_id, qty, type, note, created_at)
                VALUES (?, ?, ?, 'sale', ?, ?)
                """,
                (user_id, product_id, qty, note or "Satis", created_at),
            )

        conn.commit()
        conn.close()
        flash("Satis kaydedildi.", "success")
        return redirect(url_for("sales"))

    products_list = fetch_product_options(conn, user_id)
    sales_list = conn.execute(
        """
        SELECT s.id, s.created_at, s.total,
               COUNT(si.id) AS item_count,
               GROUP_CONCAT(p.name || ' x' || si.qty, ', ') AS items
        FROM sales s
        LEFT JOIN sale_items si ON si.sale_id = s.id
        LEFT JOIN products p ON p.id = si.product_id
        WHERE s.user_id = ?
        GROUP BY s.id
        ORDER BY s.created_at DESC
        LIMIT 50
        """,
        (user_id,)
    ).fetchall()
    conn.close()
    return render_template(
        "sales.html",
        products=products_list,
        sales_list=sales_list,
    )


@app.route("/reports")
@login_required
def reports() -> str:
    user_id = session["user_id"]
    conn = get_db()
    daily_sales = conn.execute(
        """
        SELECT DATE(created_at) AS day,
               COUNT(*) AS count,
               ROUND(SUM(total), 2) AS total
        FROM sales
        WHERE user_id = ?
        GROUP BY day
        ORDER BY day DESC
        LIMIT 30
        """,
        (user_id,)
    ).fetchall()

    daily_waste = conn.execute(
        """
        SELECT DATE(created_at) AS day,
               ROUND(SUM(qty), 2) AS qty
        FROM stock_movements
        WHERE user_id = ? AND type = 'waste'
        GROUP BY day
        ORDER BY day DESC
        LIMIT 30
        """,
        (user_id,)
    ).fetchall()
    conn.close()

    return render_template(
        "reports.html",
        daily_sales=daily_sales,
        daily_waste=daily_waste,
    )


@app.route("/admin/users")
@admin_required
def admin_users():
    """Admin panel to manage users."""
    conn = get_db()
    users = conn.execute(
        """
        SELECT id, username, full_name, is_admin, created_at
        FROM users
        ORDER BY created_at DESC
        """
    ).fetchall()
    conn.close()
    return render_template("admin_users.html", users=users)


@app.post("/admin/users/add")
@admin_required
def admin_add_user():
    """Add a new user (admin only)."""
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")
    full_name = request.form.get("full_name", "").strip()
    
    if not username or not password or not full_name:
        flash("جميع الحقول مطلوبة.", "error")
        return redirect(url_for("admin_users"))
    
    if len(password) < 6:
        flash("كلمة المرور يجب أن تكون 6 أحرف على الأقل.", "error")
        return redirect(url_for("admin_users"))
    
    conn = get_db()
    
    # Check if username already exists
    existing = conn.execute(
        "SELECT id FROM users WHERE username = ?",
        (username,)
    ).fetchone()
    
    if existing:
        conn.close()
        flash("اسم المستخدم موجود بالفعل.", "error")
        return redirect(url_for("admin_users"))
    
    # Create new user (always as regular user, not admin)
    password_hash = generate_password_hash(password)
    conn.execute(
        "INSERT INTO users (username, password_hash, full_name, is_admin) VALUES (?, ?, ?, ?)",
        (username, password_hash, full_name, 0)
    )
    conn.commit()
    conn.close()
    
    flash(f"تم إنشاء المستخدم {username} بنجاح!", "success")
    return redirect(url_for("admin_users"))


@app.post("/admin/users/edit/<int:user_id>")
@admin_required
def admin_edit_user(user_id):
    """Edit an existing user (admin only)."""
    full_name = request.form.get("full_name", "").strip()
    password = request.form.get("password", "").strip()
    
    if not full_name:
        flash("الاسم الكامل مطلوب.", "error")
        return redirect(url_for("admin_users"))
    
    conn = get_db()
    
    # Update user (without changing is_admin status)
    if password:
        if len(password) < 6:
            flash("كلمة المرور يجب أن تكون 6 أحرف على الأقل.", "error")
            conn.close()
            return redirect(url_for("admin_users"))
        
        password_hash = generate_password_hash(password)
        conn.execute(
            "UPDATE users SET full_name = ?, password_hash = ? WHERE id = ?",
            (full_name, password_hash, user_id)
        )
    else:
        conn.execute(
            "UPDATE users SET full_name = ? WHERE id = ?",
            (full_name, user_id)
        )
    
    conn.commit()
    conn.close()
    
    flash("تم تحديث المستخدم بنجاح!", "success")
    return redirect(url_for("admin_users"))


@app.post("/admin/users/delete/<int:user_id>")
@admin_required
def admin_delete_user(user_id):
    """Delete a user (admin only)."""
    # Prevent deleting yourself
    if user_id == session.get("user_id"):
        flash("لا يمكنك حذف حسابك الخاص!", "error")
        return redirect(url_for("admin_users"))
    
    conn = get_db()
    conn.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()
    conn.close()
    
    flash("تم حذف المستخدم بنجاح!", "success")
    return redirect(url_for("admin_users"))


if __name__ == "__main__":
    app.run(debug=True)
