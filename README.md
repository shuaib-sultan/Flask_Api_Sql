# 📝 Notes API – Flask + MySQL

A simple and clean Notes REST API built using **Flask** and **MySQL**.  
The project follows a clear architecture using layered separation (Routes → Services → Models → Utils) to keep the code maintainable and scalable.

---

## 📂 Project Structure

app/
├── models/
│ ├── database.py
│ ├── notes_models.py
│
├── routes/
│ ├── notes.py
│
├── services/
│ ├── note_service.py
│
├── utils/
│ ├── error_handler.py
│ ├── response.py
│ ├── validator.py
|
│── config.py
├── init.py
└── run_app.py

---

## ⚙️ Features

- Clean and modular project structure  
- Uses **Blueprints** for route management  
- Separate **Service Layer** for application logic  
- **Models Layer** for all database interactions  
- Centralized **Validation System**  
- Unified **Error Handler**  
---

## 🛠️ Technologies Used

- Python 3.x  
- Flask  
- MySQL  
- mysql-connector-python  
- Postman / Thunder Client (for testing)

---

## 🚀 Running the Project Locally

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

---

### 2️⃣ Create the Database

Run inside MySQL:

```sql
CREATE DATABASE notes;

USE notes;

CREATE TABLE note (
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(255) NOT NULL,
    content TEXT NOT NULL
);
```
### 3️⃣ Start the Server
```bash
python run_app.py
```
Default server URL:
```link
http://127.0.0.1:5000/
```
---
## 📡 API Endpoints
### ✔️ Get all notes
```bash
GET /notes
```

### ✔️ Get a note by ID
```bash
GET /note/<id>
```

### ✔️ Create a new note
```bash
POST /note
```

JSON Body Example:
```json
{
  "title": "My Note",
  "content": "This is a new note."
}
```

### ✔️ Update a note
```bash
PUT /note/<id>
```
### ✔️ Delete a note
```bash
DELETE /note/<id>
```
---

## 📁 File Descriptions
### 🔹 models/database.py

Handles database connection and SQL query execution.

### 🔹 models/notes_models.py

Direct database CRUD operations.

### 🔹 services/note_service.py

Core business logic and validation flow.

### 🔹 routes/notes.py

Defines API endpoints using Flask blueprints.

### 🔹 utils/validator.py

Validation for types, empty fields, and syntax.

### 🔹 utils/response.py

Unified response builder (success & error formats).

### 🔹 utils/error_handler.py

Global error handling (404, 500, 405).

---

## 🧪 Example Successful Response
```json
{
  "data": [
    {
      "id": 1,
      "title": "Example",
      "content": "Example content"
    }
  ],
  "status": "success",
  "message": "Retrive the note with id 1",
}
```
---
## 👨‍💻 Author
Shuaib
Clean Code • Python Developer • API Builder

---

## ⭐ Notes

- JWT authentication can be added easily in future versions.

- The structure is scalable for future features such as pagination, rate limiting, and Docker.

- Suitable as a starting template for Flask REST APIs.

