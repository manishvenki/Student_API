from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

students = {}

def calculate_grade(marks):
    marks = int(marks)
    if marks >= 90: return "A", "Excellent ✨"
    elif marks >= 75: return "B", "Very Good 👍"
    elif marks >= 50: return "C", "Good 🎓"
    else: return "F", "Needs Improvement 📚"

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)

@app.route('/students', methods=['POST'])
def add_student():
    data = request.json
    name, marks = data['name'], int(data['marks'])
    grade, performance = calculate_grade(marks)
    
    # Generate a unique ID based on timestamp or length
    import time
    new_id = str(int(time.time() * 1000)) 
    
    students[new_id] = {
        "name": name, "marks": marks, 
        "grade": grade, "performance": performance
    }
    return jsonify({"message": "Success"})

@app.route('/students/<id>', methods=['DELETE'])
def delete_student(id):
    if id in students:
        del students[id]
        return jsonify({"message": "Student deleted"})
    return jsonify({"message": "Not found"}), 404

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)