from flask import Flask, request, jsonify
from flask_migrate import Migrate
from models import db, Hero, Power, HeroPower
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
migrate = Migrate(app, db)

# ---------- Error handlers ----------
@app.errorhandler(404)
def not_found(_):
    return jsonify({"error": "Not found"}), 404

@app.errorhandler(400)
def bad_request(e):
    return jsonify({"errors": ["validation errors"]}), 400

# ---------- Routes ----------

# a. GET /heroes
@app.get("/heroes")
def get_heroes():
    heroes = Hero.query.all()
    return jsonify([h.to_dict(only=("id", "name", "super_name")) for h in heroes])

# b. GET /heroes/:id
@app.get("/heroes/<int:hero_id>")
def get_hero(hero_id):
    hero = Hero.query.get(hero_id)
    if not hero:
        return jsonify({"error": "Hero not found"}), 404
    return jsonify(hero.to_dict())

# c. GET /powers
@app.get("/powers")
def get_powers():
    powers = Power.query.all()
    return jsonify([p.to_dict(only=("id", "name", "description")) for p in powers])

# d. GET /powers/:id
@app.get("/powers/<int:power_id>")
def get_power(power_id):
    power = Power.query.get(power_id)
    if not power:
        return jsonify({"error": "Power not found"}), 404
    return jsonify(power.to_dict(only=("id", "name", "description")))

# e. PATCH /powers/:id
@app.patch("/powers/<int:power_id>")
def patch_power(power_id):
    power = Power.query.get(power_id)
    if not power:
        return jsonify({"error": "Power not found"}), 404

    data = request.get_json() or {}
    description = data.get("description")

    if description is None:
        return jsonify({"errors": ["validation errors"]}), 400

    power.description = description
    try:
        db.session.commit()
    except Exception:
        db.session.rollback()
        return jsonify({"errors": ["validation errors"]}), 400

    return jsonify(power.to_dict(only=("id", "name", "description")))

# f. POST /hero_powers
@app.post("/hero_powers")
def create_hero_power():
    data = request.get_json() or {}
    strength = data.get("strength")
    power_id = data.get("power_id")
    hero_id = data.get("hero_id")

    if not all([strength, power_id, hero_id]):
        return jsonify({"errors": ["validation errors"]}), 400

    hero = Hero.query.get(hero_id)
    power = Power.query.get(power_id)
    if not hero or not power:
        return jsonify({"errors": ["validation errors"]}), 400

    hp = HeroPower(strength=strength, hero_id=hero_id, power_id=power_id)
    db.session.add(hp)
    try:
        db.session.commit()
    except Exception:
        db.session.rollback()
        return jsonify({"errors": ["validation errors"]}), 400

    return jsonify(hp.to_dict(include_nested=True)), 201

if __name__ == "__main__":
    app.run(port=5555, debug=True)