from app import app, db
from models import Hero, Power, HeroPower

def run():
    with app.app_context():
        # Clear existing data
        HeroPower.query.delete()
        Hero.query.delete()
        Power.query.delete()
        db.session.commit()

        # Seed heroes
        heroes = [
            {"name": "Kamala Khan", "super_name": "Ms. Marvel"},
            {"name": "Doreen Green", "super_name": "Squirrel Girl"},
            {"name": "Gwen Stacy", "super_name": "Spider-Gwen"},
            {"name": "Janet Van Dyne", "super_name": "The Wasp"},
            {"name": "Wanda Maximoff", "super_name": "Scarlet Witch"},
            {"name": "Carol Danvers", "super_name": "Captain Marvel"},
            {"name": "Jean Grey", "super_name": "Dark Phoenix"},
            {"name": "Ororo Munroe", "super_name": "Storm"},
            {"name": "Kitty Pryde", "super_name": "Shadowcat"},
            {"name": "Elektra Natchios", "super_name": "Elektra"},
        ]
        hero_objs = [Hero(**h) for h in heroes]
        db.session.add_all(hero_objs)

        # Seed powers (descriptions >= 20 chars)
        powers = [
            {"name": "super strength", "description": "gives the wielder super-human strengths"},
            {"name": "flight", "description": "gives the wielder the ability to fly through the skies at supersonic speed"},
            {"name": "super human senses", "description": "allows the wielder to use her senses at a super-human level"},
            {"name": "elasticity", "description": "can stretch the human body to extreme lengths"},
        ]
        power_objs = [Power(**p) for p in powers]
        db.session.add_all(power_objs)
        db.session.commit()

        # Example hero_power associations
        hp1 = HeroPower(strength="Strong", hero_id=1, power_id=2)   # Kamala + flight
        hp2 = HeroPower(strength="Average", hero_id=3, power_id=1)  # Gwen + super strength
        db.session.add_all([hp1, hp2])
        db.session.commit()

        print("Seed complete.")

if __name__ == "__main__":
    run()