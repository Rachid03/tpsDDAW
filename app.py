from flask import Flask, request
#Flask app init
app = Flask(__name__)
students=[{"id":1,"name":"Youcef", "age":21},{"id":2,"name":"Guerif" , "age": 109}]

@app.route('/')
def home():
    return "Hello!"

@app.route('/students' , methods=['GET'])
def get_students():
    "jsonify transform students en json"
    return jsonify(students)

@app.route('/students' , methods=['POST'])
def add_student():
    new_student = request.get_json()
    new_student["id"] = len(students) + 1
    students.append(new_student)
    return jsonify(new_student) , 201

@app.route('/students/<int:id>' , methods=['GET'])
def update_student():
    student = next((s for s in students if s["id"]==1), None)
    if student :
        return jsonify(student)
    return jsonify({"error": "student not found"}) , 404

@app.route('/students/<int:id>' , methods=['PUT'])
def update_student(id):
     student=next((s for s in students if s["id"]==id), None)
     if student :
        data=request.get_json()
        student.update(data)
     return jsonify({"error": "student not found"}) , 404

@app.route("/students/<int:id>", methods=["DELETE"])
def delete_student(id):
    for i, s in enumerate(students):
        if s["id"] == id:
            del students[i]
            return jsonify({"success": True}), 200

    return jsonify({"success": False, "error": "Student not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)

