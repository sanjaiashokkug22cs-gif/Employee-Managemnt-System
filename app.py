from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
from bson import ObjectId
import json
from datetime import datetime

app = Flask(__name__)
CORS(app)

# MongoDB Connection
client = MongoClient("mongodb://localhost:27017/")
db = client['employee_management_system']

def serialize_doc(doc):
    if doc is None:
        return None
    doc['_id'] = str(doc['_id'])
    return doc

# --- Auth Endpoints ---
@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = data.get('password')
    
    user = db.employees.find_one({"email": email, "password": password})
    if user:
        return jsonify(serialize_doc(user)), 200
    return jsonify({"error": "Invalid credentials"}), 401

# --- Employee Endpoints ---
@app.route('/api/employees', methods=['GET'])
def get_employees():
    employees = list(db.employees.find())
    return jsonify([serialize_doc(e) for e in employees]), 200

@app.route('/api/employees', methods=['POST'])
def add_employee():
    data = request.json
    # Basic auto-increment ID logic for compatibility with existing frontend
    last_emp = db.employees.find_one(sort=[("id", -1)])
    new_id = (last_emp['id'] + 1) if last_emp else 1
    
    data['id'] = new_id
    result = db.employees.insert_one(data)
    data['_id'] = str(result.inserted_id)
    return jsonify(data), 201

# --- Attendance Endpoints ---
@app.route('/api/attendance', methods=['GET'])
def get_attendance():
    logs = list(db.attendance_logs.find())
    return jsonify([serialize_doc(l) for l in logs]), 200

@app.route('/api/attendance', methods=['POST'])
def add_attendance():
    data = request.json
    data['timestamp'] = datetime.now().timestamp() * 1000
    db.attendance_logs.insert_one(data)
    return jsonify({"message": "Attendance logged"}), 201

# --- Leave Endpoints ---
@app.route('/api/leaves', methods=['GET'])
def get_leaves():
    requests = list(db.leave_requests.find())
    return jsonify([serialize_doc(r) for r in requests]), 200

@app.route('/api/leaves', methods=['POST'])
def submit_leave():
    data = request.json
    data['status'] = 'pending'
    data['timestamp'] = datetime.now().timestamp() * 1000
    result = db.leave_requests.insert_one(data)
    data['_id'] = str(result.inserted_id)
    return jsonify(data), 201

@app.route('/api/leaves/<id>', methods=['PATCH'])
def update_leave(id):
    data = request.json
    status = data.get('status')
    db.leave_requests.update_one({"_id": ObjectId(id)}, {"$set": {"status": status}})
    return jsonify({"message": "Leave updated"}), 200

# --- Project/Asset Endpoints ---
@app.route('/api/projects', methods=['GET'])
def get_projects():
    assignments = list(db.project_assignments.find())
    return jsonify([serialize_doc(a) for a in assignments]), 200

@app.route('/api/projects', methods=['POST'])
def assign_project():
    data = request.json
    data['timestamp'] = datetime.now().timestamp() * 1000
    result = db.project_assignments.insert_one(data)
    data['_id'] = str(result.inserted_id)
    return jsonify(data), 201

# --- Payroll Endpoints ---
@app.route('/api/payroll', methods=['GET'])
def get_payroll():
    logs = list(db.payroll_logs.find())
    return jsonify([serialize_doc(l) for l in logs]), 200

@app.route('/api/payroll', methods=['POST'])
def add_payroll():
    data = request.json
    data['timestamp'] = datetime.now().timestamp() * 1000
    result = db.payroll_logs.insert_one(data)
    data['_id'] = str(result.inserted_id)
    return jsonify(data), 201

if __name__ == '__main__':
    app.run(debug=True, port=5000)
