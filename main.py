
from flask import Flask, request, jsonify

app = Flask(__name__)

students = [
    {"id": 1, "name": "Rahul", "age": 20, "course": "Python"},
    {"id": 2, "name": "Priya", "age": 21, "course": "Java"},
    {"id": 3, "name": "Amit", "age": 22, "course": "AI"}
]


@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)



@app.route('/students/<int:id>', methods=['GET'])
def get_student(id):
    for student in students:
        if student["id"] == id:
            return jsonify(student)

    return jsonify({"message": "Student not found"}), 404



@app.route('/students', methods=['POST'])
def add_student():
    data = request.get_json()

    new_student = {
        "id": max([s["id"] for s in students], default=0) + 1,
        "name": data["name"],
        "age": data["age"],
        "course": data["course"]
    }

    students.append(new_student)

    return jsonify({
        "message": "Student added successfully",
        "student": new_student
    }), 201



@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    data = request.get_json()

    for student in students:
        if student["id"] == id:
            student["name"] = data.get("name", student["name"])
            student["age"] = data.get("age", student["age"])
            student["course"] = data.get("course", student["course"])

            return jsonify({
                "message": "Student updated successfully",
                "student": student
            })

    return jsonify({"message": "Student not found"}), 404



@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    for student in students:
        if student["id"] == id:
            students.remove(student)

            return jsonify({
                "message": "Student deleted successfully"
            })

    return jsonify({"message": "Student not found"}), 404


if __name__ == '__main__':
    app.run(debug=True)
