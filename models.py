from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates

db = SQLAlchemy()

class HeroPower(db.Model):
    __tablename__ = "hero_powers"

    id = db.Column(db.Integer, primary_key=True)
    strength = db.Column(db.String, nullable=False)

    hero_id = db.Column(db.Integer, db.ForeignKey("heroes.id", ondelete="CASCADE"), nullable=False)
    power_id = db.Column(db.Integer, db.ForeignKey("powers.id", ondelete="CASCADE"), nullable=False)

    hero = db.relationship("Hero", back_populates="hero_powers")
    power = db.relationship("Power", back_populates="hero_powers")

    @validates("strength")
    def validate_strength(self, key, value):
        allowed = {"Strong", "Weak", "Average"}
        if value not in allowed:
            raise ValueError("strength must be one of: Strong, Weak, Average")
        return value

    def to_dict(self, include_power=False, include_hero=False, only=None):
        d = {
            "id": self.id,
            "hero_id": self.hero_id,
            "power_id": self.power_id,
            "strength": self.strength,
        }
        if only:
            return {k: d[k] for k in only}
        if include_power:
            d["power"] = self.power.to_dict(only=("id", "name", "description"))
        if include_hero:
            d["hero"] = self.hero.to_dict(only=("id", "name", "super_name"))
        return d


class Hero(db.Model):
    __tablename__ = "heroes"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    super_name = db.Column(db.String, nullable=False)

    hero_powers = db.relationship(
        "HeroPower",
        back_populates="hero",
        cascade="all, delete-orphan",
        passive_deletes=True
    )

    def to_dict(self, only=None):
        d = {
            "id": self.id,
            "name": self.name,
            "super_name": self.super_name,
            # Only include powers, not hero again
            "hero_powers": [
                hp.to_dict(include_power=True) for hp in self.hero_powers
            ],
        }
        if only:
            return {k: d[k] for k in only}
        return d


class Power(db.Model):
    __tablename__ = "powers"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    description = db.Column(db.String, nullable=False)

    hero_powers = db.relationship(
        "HeroPower",
        back_populates="power",
        cascade="all, delete-orphan",
        passive_deletes=True
    )

    @validates("description")
    def validate_description(self, key, value):
        if not value or len(value.strip()) < 20:
            raise ValueError("description must be present and at least 20 characters long")
        return value.strip()

    def to_dict(self, only=None):
        d = {
            "id": self.id,
            "name": self.name,
            "description": self.description,
        }
        if only:
            return {k: d[k] for k in only}
        return d