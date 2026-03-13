import json
import os
from datetime import datetime
from flask import Flask, jsonify, request, abort

app = Flask(__name__)

# Define the path to the courses JSON file
COURSES_FILE = 'data/courses.json'

# Ensure the data directory exists
os.makedirs(os.path.dirname(COURSES_FILE), exist_ok=True)

# Ensure the courses.json file exists
if not os.path.exists(COURSES_FILE):
    with open(COURSES_FILE, 'w') as f:
        json.dump([], f)

# Helper function to load courses from the JSON file
def load_courses():
    """Load courses from the JSON file."""
    try:
        with open(COURSES_FILE, 'r') as f:
            courses = json.load(f)
        return courses
    except (json.JSONDecodeError, IOError) as e:
        abort(500, description="Error reading courses file: " + str(e))

# Helper function to save courses to the JSON file
def save_courses(courses):
    """Save courses to the JSON file."""
    try:
        with open(COURSES_FILE, 'w') as f:
            json.dump(courses, f, indent=4)
    except IOError as e:
        abort(500, description="Error writing to courses file: " + str(e))

# Helper function to validate course data
def validate_course_data(data):
    """Validate course data for required fields and valid status."""
    required_fields = ['name', 'description', 'target_date', 'status']
    for field in required_fields:
        if field not in data:
            abort(400, description=f"Missing required field: {field}")

    valid_statuses = ["Not Started", "In Progress", "Completed"]
    if data['status'] not in valid_statuses:
        abort(400, description=f"Invalid status value. Must be one of {valid_statuses}")

# Helper function to generate a new course ID
def generate_course_id():
    """Generate a new course ID."""
    courses = load_courses()
    return max((course['id'] for course in courses), default=0) + 1

# Helper function to generate a timestamp
def generate_timestamp():
    """Generate a timestamp."""
    return datetime.utcnow().isoformat()

@app.route('/api/courses', methods=['POST'])
def create_course():
    """Add a new course."""
    data = request.get_json()
    validate_course_data(data)
    data['id'] = generate_course_id()
    data['created_at'] = generate_timestamp()
    courses = load_courses()
    courses.append(data)
    save_courses(courses)
    return jsonify(data), 201

@app.route('/api/courses', methods=['GET'])
def get_courses():
    """Get all courses."""
    courses = load_courses()
    return jsonify(courses)

@app.route('/api/courses/<int:course_id>', methods=['GET'])
def get_course(course_id):
    """Get a specific course."""
    courses = load_courses()
    course = next((course for course in courses if course['id'] == course_id), None)
    if course:
        return jsonify(course)
    else:
        abort(404, description="Course not found")

@app.route('/api/courses/<int:course_id>', methods=['PUT'])
def update_course(course_id):
    """Update a course."""
    data = request.get_json()
    validate_course_data(data)
    courses = load_courses()
    course = next((course for course in courses if course['id'] == course_id), None)
    if course:
        course.update(data)
        course['updated_at'] = generate_timestamp()
        save_courses(courses)
        return jsonify(course)
    else:
        abort(404, description="Course not found")

@app.route('/api/courses/<int:course_id>', methods=['DELETE'])
def delete_course(course_id):
    """Delete a course."""
    courses = load_courses()
    course = next((course for course in courses if course['id'] == course_id), None)
    if course:
        courses.remove(course)
        save_courses(courses)
        return jsonify({"message": "Course deleted successfully"})
    else:
        abort(404, description="Course not found")

@app.route('/api/courses/stats', methods=['GET'])
def get_course_stats():
    """Return statistics about courses."""
    courses = load_courses()
    
    total_courses = len(courses)
    status_count = {
        "Not Started": 0,
        "In Progress": 0,
        "Completed": 0
    }
    
    for course in courses:
        status = course['status']
        if status in status_count:
            status_count[status] += 1
    
    stats = {
        "total_courses": total_courses,
        "status_count": status_count
    }
    
    return jsonify(stats)


# Error handlers
@app.errorhandler(400)
def bad_request(error):
    """Handle 400 Bad Request errors."""
    response = jsonify({'error': 'Bad Request', 'message': error.description})
    response.status_code = 400
    return response

@app.errorhandler(404)
def not_found(error):
    """Handle 404 Not Found errors."""
    response = jsonify({'error': 'Not Found', 'message': error.description})
    response.status_code = 404
    return response

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 Internal Server Error."""
    response = jsonify({'error': 'Internal Server Error', 'message': error.description})
    response.status_code = 500
    return response

if __name__ == '__main__':
    app.run(debug=True)