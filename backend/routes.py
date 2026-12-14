from flask import Blueprint, jsonify, request, session
import models

api = Blueprint("api", __name__, url_prefix="/api")


def admin_required():
    return request.headers.get("X-Admin-Key") == request.app_config["admin_password"]


@api.get("/config")
def get_config():
    c = request.app_config
    return jsonify({"name": c["name"], "tagline": c["tagline"], "primary": c["primary"], "currency": c.get("currency", "KSh"), "delivery_fee": c["delivery_fee"]})


@api.get("/products")
def get_products():
    return jsonify(models.products(request.app_config))


@api.post("/auth/register")
def register():
    try:
        user = models.register_user(request.app_config, **request.get_json(force=True))
        session["user_id"] = user["id"]
        session["user"] = user
        return jsonify(user), 201
    except (ValueError, TypeError, KeyError) as exc:
        return jsonify({"error": str(exc)}), 400


@api.post("/auth/login")
def login():
    try:
        user = models.authenticate_user(request.app_config, **request.get_json(force=True))
        session["user_id"] = user["id"]
        session["user"] = user
        return jsonify(user)
    except (ValueError, TypeError, KeyError) as exc:
        return jsonify({"error": str(exc)}), 401


@api.post("/auth/logout")
def logout():
    session.clear()
    return jsonify({"ok": True})


@api.get("/auth/me")
def current_user():
    return jsonify(session.get("user"))


@api.get("/account/orders")
def account_orders():
    if not session.get("user_id"):
        return jsonify({"error": "Sign in to view your orders"}), 401
    return jsonify(models.user_orders(request.app_config, session["user_id"]))


@api.post("/prescriptions")
def upload_prescription():
    try:
        data = request.get_json(force=True)
        return jsonify({"id": models.add_prescription(request.app_config, data["filename"], session.get("user_id"))}), 201
    except (ValueError, TypeError, KeyError) as exc:
        return jsonify({"error": str(exc)}), 400


@api.post("/orders")
def create_order():
    try:
        return jsonify(models.place_order(request.app_config, request.get_json(force=True), session.get("user_id"))), 201
    except (ValueError, TypeError) as exc:
        return jsonify({"error": str(exc)}), 400


def protected(fn):
    def wrapper(*args, **kwargs):
        if not admin_required():
            return jsonify({"error": "Unauthorized"}), 401
        return fn(*args, **kwargs)
    wrapper.__name__ = fn.__name__
    return wrapper


@api.get("/admin/orders")
@protected
def get_orders():
    return jsonify(models.admin_orders(request.app_config))


@api.get("/admin/stock_log")
@protected
def get_stock_log():
    return jsonify(models.stock_log(request.app_config))


@api.get("/admin/prescriptions")
@protected
def get_prescriptions():
    return jsonify(models.admin_prescriptions(request.app_config))


@api.post("/admin/prescription_status")
@protected
def prescription_status():
    try:
        data = request.get_json(force=True)
        models.update_prescription_status(request.app_config, int(data["id"]), data["status"])
        return jsonify({"ok": True})
    except (ValueError, TypeError, KeyError) as exc:
        return jsonify({"error": str(exc)}), 400


@api.post("/admin/products")
@protected
def create_product():
    try:
        return jsonify({"id": models.add_product(request.app_config, request.get_json(force=True))}), 201
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid product details"}), 400


@api.post("/admin/restock")
@protected
def do_restock():
    try:
        data = request.get_json(force=True)
        models.restock(request.app_config, int(data["id"]), int(data["quantity"]))
        return jsonify({"ok": True})
    except (ValueError, TypeError, KeyError) as exc:
        return jsonify({"error": str(exc)}), 400


@api.post("/admin/order_status")
@protected
def do_status():
    try:
        data = request.get_json(force=True)
        models.update_status(request.app_config, int(data["id"]), data["status"])
        return jsonify({"ok": True})
    except (ValueError, TypeError, KeyError) as exc:
        return jsonify({"error": str(exc)}), 400
