from flask import Flask, request, jsonify
from flask_pymongo import PyMongo
from bson.objectid import ObjectId
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

app.config["MONGO_URI"] = "mongodb://mongo:27017/contactbook"
mongo = PyMongo(app)

@app.route('/contacts', methods=['POST'])
def add_contact():
    data = request.json
    contact_id = mongo.db.contacts.insert_one(data).inserted_id
    return jsonify({"id": str(contact_id)}), 201

@app.route('/contacts', methods=['GET'])
def get_contacts():
    contacts = []
    for contact in mongo.db.contacts.find():
        contact['_id'] = str(contact['_id'])
        contacts.append(contact)
    return jsonify(contacts)

@app.route('/contacts/<id>', methods=['GET'])
def get_contact(id):
    contact = mongo.db.contacts.find_one({"_id": ObjectId(id)})
    if contact:
        contact['_id'] = str(contact['_id'])
        return jsonify(contact)
    return jsonify({"error": "Not found"}), 404

@app.route('/contacts/<id>', methods=['PUT'])
def update_contact(id):
    data = request.json
    result = mongo.db.contacts.update_one({"_id": ObjectId(id)}, {"$set": data})
    if result.modified_count:
        return jsonify({"message": "Updated"})
    return jsonify({"message": "No changes made"})

@app.route('/contacts/<id>', methods=['DELETE'])
def delete_contact(id):
    result = mongo.db.contacts.delete_one({"_id": ObjectId(id)})
    if result.deleted_count:
        return jsonify({"message": "Deleted"})
    return jsonify({"error": "Not found"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
