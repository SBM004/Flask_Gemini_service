from flask import Blueprint, request, jsonify
from src.db import db
from src.models.User_models import User
import uuid

user_route = Blueprint('user_route', __name__)

@user_route.route('/')
def get_all():
    users = User.query.all()
    lists = [{"id": user.user_id, "name": user.name, "email": user.email, "role": user.role} for user in users]
    return jsonify(lists)

@user_route.route('/register', methods=['POST'])
def register():
    body = request.get_json()
    required = {"name", "email", "password", "role", "phone_number"}
    if not body or not required.issubset(body):
        return jsonify({"message": "the data is incomplete"}), 400
    user = User.query.filter_by(email=body["email"]).first()
    if user:
        return jsonify({"message": "the email is already present"}), 409
    userid = str(uuid.uuid4())
    user = User(user_id=userid, name=body["name"], email=body["email"], password=body["password"], role=body["role"], phone_number=body["phone_number"])
    db.session.add(user)
    db.session.commit()
    return jsonify({"message": "done"}), 201

@user_route.route('/update', methods=['PUT'])
def upd():
    body = request.get_json()
    user = User.query.filter_by(user_id=body.get("user_id")).first()
    if not user:
        return jsonify({"message": "not found"}), 404
    user.name = body["name"]
    user.password = body["password"]
    user.email = body["email"]
    db.session.commit()
    return jsonify({"message": "updated"})
