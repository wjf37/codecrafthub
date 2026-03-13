# CodeCraftHub
Welcome to CodeCraftHub, a simple personalized learning platform designed for developers who want to track courses they wish to learn. This project is perfect for beginners learning REST APIs, offering a straightforward way to manage your learning journey without the complexity of a database or user authentication.

## Project Overview and Description
CodeCraftHub is a Flask-based web application that allows users to manage their learning courses through a RESTful API. Each course can track its name, description, target completion date, current status, and creation timestamp. The application stores data in a simple JSON file, making it easy to understand and modify. This project focuses on teaching the basics of REST APIs, including CRUD (Create, Read, Update, Delete) operations, without the overhead of authentication or database management.

## Features List
- **RESTful API**: Easily manage your courses with a RESTful interface.
- **Data Storage**: Courses are stored in a JSON file, simplifying data management.
- **CRUD Operations**: Perform Create, Read, Update, and Delete operations on your courses.
- **No Authentication Needed**: Focus on learning REST APIs without the complexity of user management.
- **Simple JSON File**: All course data is stored in a
`courses.json`
file located in the
`data/`
directory.
## Installation Instructions
To get started with CodeCraftHub, follow these step-by-step installation instructions:

1. **Clone the Repository**:
```shell
git clone https://github.com/yourusername/CodeCraftHub.git
cd CodeCraftHub
```
2. **Install Dependencies**: Ensure you have Python installed on your system. Then, install Flask by running:
```shell
pip install Flask
```
3. **Project Structure**: Your project directory should look like this:
```
CodeCraftHub/
├── app.py
├── data/
│   └── courses.json
├── requirements.txt
└── README.md
```
4. **Create**
`courses.json`
**(if not automatically created)**: If
`courses.json`
does not exist in the
`data/`
directory, you can manually create it with the following content:
```
[]
```

## How to Run the Application
To run the CodeCraftHub application, follow these steps:

1. **Navigate to the Project Directory**: Open your terminal and navigate to the project directory:
```shell
cd CodeCraftHub
```
2. **Run the Flask App**: Execute the following command to start the Flask development server:
```shell
python app.py
```
3. **Access the API**: Once the server is running, you can access the API by navigating to
```
http://127.0.0.1:5000
```
in your web browser or by using an API client like Postman.

## API Endpoints Documentation
Below is the documentation for the API endpoints available in CodeCraftHub. Each endpoint is designed to perform specific operations on your course data.

### POST /api/courses
- **Description**: Add a new course.
- **Request Body Example**:
```json
{
  "name": "Python Basics",
  "description": "Learn the basics of Python programming.",
  "target_date": "2023-12-31",
  "status": "Not Started"
}
```
- **Response Example**:
```json
{
  "id": 1,
  "name": "Python Basics",
  "description": "Learn the basics of Python programming.",
  "target_date": "2023-12-31",
  "status": "Not Started",
  "created_at": "2023-04-01T12:00:00"
}
```
### GET /api/courses
- **Description**: Retrieve all courses.
- **Response Example**:
```json
[
  {
    "id": 1,
    "name": "Python Basics",
    "description": "Learn the basics of Python programming.",
    "target_date": "2023-12-31",
    "status": "Not Started",
    "created_at": "2023-04-01T12:00:00"
  }
]
```
### GET /api/courses/<id>
- **Description**: Retrieve a specific course by its ID.
- **Response Example**:
```json
{
  "id": 1,
  "name": "Python Basics",
  "description": "Learn the basics of Python programming.",
  "target_date": "2023-12-31",
  "status": "Not Started",
  "created_at": "2023-04-01T12:00:00"
}
```
- **Error Scenario**:
    - If the course is not found, you will receive a 404 error.
### PUT /api/courses/<id>
- **Description**: Update an existing course.
- **Request Body Example**:
```json
{
  "name": "Python Advanced",
  "description": "Learn advanced Python programming.",
  "target_date": "2023-12-31",
  "status": "In Progress"
}
```
- **Response Example**:
```json
{
  "id": 1,
  "name": "Python Advanced",
  "description": "Learn advanced Python programming.",
  "target_date": "2023-12-31",
  "status": "In Progress",
  "created_at": "2023-04-01T12:00:00",
  "updated_at": "2023-04-02T12:00:00"
}
```
- **Error Scenario**:
    - If the course is not found, you will receive a 404 error.
### DELETE /api/courses/<id>
- **Description**: Delete a course.
- **Response Example**:
```json
{
  "message": "Course deleted successfully"
}
```
- **Error Scenario**:
    - If the course is not found, you will receive a 404 error.
### Testing Instructions
To ensure the CodeCraftHub API works as expected, you can use
`curl`
commands to test each endpoint. Here are some examples:

1. **Add a New Course**:
```shell
curl -X POST -H "Content-Type: application/json" -d '{"name": "Python Basics", "description": "Learn Python", "target_date": "2023-12-31", "status": "Not Started"}' http://127.0.0.1:5000/api/courses
```
2. **Get All Courses**:
```shell
curl -X GET http://127.0.0.1:5000/api/courses
```
3. **Get a Specific Course**:
```shell
curl -X GET http://127.0.0.1:5000/api/courses/1
```
4. **Update a Course**:
```shell
curl -X PUT -H "Content-Type: application/json" -d '{"name": "Python Advanced", "description": "Advanced Python", "target_date": "2023-12-31", "status": "In Progress"}' http://127.0.0.1:5000/api/courses/1
```
5. **Delete a Course**:
```shell
curl -X DELETE http://127.0.0.1:5000/api/courses/1
```
## Troubleshooting Common Issues
- **Server Not Running**: Ensure you have started the Flask app by running
`python app.py`
in your terminal.
- **JSON File Not Found**: Make sure
`courses.json`
exists in the
`data/`
directory. If it doesn't, create it manually with an empty array
`[]`
.
- **Invalid JSON Payload**: Ensure your JSON payload is correctly formatted. Use tools like JSON validators to check your payload before sending it.
- **Missing Required Fields**: Ensure all required fields (
`name`
,
`description`
,
`target_date`
,
`status`
) are included in your POST and PUT requests.
## Project Structure Explanation
Understanding the project structure is crucial for navigating and modifying the CodeCraftHub application. Here's a breakdown of the project structure:
- `app.py`
: The main Flask application file. This file contains the code for setting up the Flask app and defining the API endpoints.
- `data/courses.json`
: The JSON file where all course data is stored. This file is read from and written to by the application to persist course data.
- `requirements.txt`
: A file listing the Python dependencies required for the project. In this case, it primarily includes Flask.
- `README.md`
: This file! It provides an overview of the project, instructions for installation, usage, and troubleshooting.
## Conclusion
CodeCraftHub is a simple yet effective project for beginners to learn about REST APIs using Flask. By following this README, you should be able to set up, run, and interact with the API to manage your learning courses. As you become more comfortable with the basics, consider expanding the project by adding features like authentication, more complex data structures, or even a web frontend. Happy coding!