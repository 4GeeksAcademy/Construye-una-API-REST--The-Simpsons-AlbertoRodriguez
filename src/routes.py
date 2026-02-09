from flask import Blueprint,jsonify,request
from models import User, db, Character, Locations

api = Blueprint("api", __name__)

@api.route("/users",methods=["GET"])
def get_users():
    users=User.query.all()
    response = [user.serialize() for user in users]
    print(users)
    return jsonify(response), 200

@api.route("/users/<int:user_id>",methods=["GET"])
def get_user(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user.serialize()), 200

@api.route("/characters",methods=["GET"])
def get_characters():
    characters=Character.query.all()
    response = [character.serialize() for character in characters]
    print(characters)
    return jsonify(response), 200

@api.route("/characters/<int:character_id>",methods=["GET"])
def get_character(character_id):
    character = Character.query.get(character_id)
    if not character:
        return jsonify({"error": "Character not found"}), 404
    return jsonify(character.serialize()), 200

@api.route("/locations",methods=["GET"])
def get_locations():
    locations=Locations.query.all()
    response = [location.serialize() for location in locations]
    print(locations)
    return jsonify(response), 200

@api.route("/locations/<int:location_id>",methods=["GET"])
def get_location(location_id):
    location = Locations.query.get(location_id)
    if not location:
        return jsonify({"error": "Location not found"}), 404
    return jsonify(location.serialize()), 200


@api.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    if not data.get("email") or not data.get("password"):
        return jsonify({"error": "Email and password are required"}), 400
    
    new_user = User(
        email= data["email"],
        password = data["password"]
    )

    db.session.add(new_user)
    db.session.commit()
    return jsonify(new_user.serialize()), 201
    

@api.route("/characters/<int:character_id>", methods=["DELETE"])
def delete_character(character_id):
    character = Character.query.get(character_id)
    if not character:
        return jsonify({"error": "Character not found"}), 404
    
    db.session.delete(character)
    db.session.commit()
    
    return jsonify({"message": "Character deleted successfully"}), 200


@api.route("/locations/<int:location_id>", methods=["DELETE"])
def delete_location(location_id):
    location = Locations.query.get(location_id)
    if not location:
        return jsonify({"error": "Location not found"}), 404
    
    db.session.delete(location)
    db.session.commit()
    
    return jsonify({"message": "Location deleted successfully"}), 200




