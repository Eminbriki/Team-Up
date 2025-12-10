from fastapi import FastAPI, Form
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
import uuid
from backend.database import get_connection, setup_database

setup_database()

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
def home():
    return FileResponse("templates/index.html")

@app.post("/api/create_user")
def create_user(
    first_name: str = Form(...),
    last_name: str = Form(...),
    matriculation_number: str = Form(...),
    email: str = Form(...),
    study_program: str = Form(...)
):
    conn = get_connection()
    cursor = conn.cursor()

    user_id = str(uuid.uuid4())

    cursor.execute("""
        INSERT INTO users (
            id, first_name, last_name, matriculation_number, email, study_program
        ) VALUES (?, ?, ?, ?, ?, ?)
    """, (user_id, first_name, last_name, matriculation_number, email, study_program))


    conn.commit()
    conn.close()

    return {"message": "User created", "user_id": user_id}

@app.get("/api/users")
def list_users():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    return {"users": [dict(user) for user in users]}

@app.post("/api/create_project")
def create_project(
    title: str = Form(...),
    description: str = Form(...),
    long_description: str = Form(...),
    supervisor: str = Form(...),
    skills: str = Form(...),
    ects: int = Form(...),
    pdf_url: str = Form(...),
    study_programs: str = Form(...)
):
    conn = get_connection()
    cursor = conn.cursor()

    project_id = str(uuid.uuid4())

    cursor.execute("""
        INSERT INTO projects (
            id, title, description, long_description, supervisor, 
            skills, ects, pdf_url, study_programs
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (project_id, title, description, long_description, supervisor,
          skills, ects, pdf_url, study_programs))

    conn.commit()
    conn.close()

    return {"message": "Project created", "project_id": project_id}


@app.get("/api/projects")
def get_projects():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM projects")
    rows = cursor.fetchall()

    return {"projects": [dict(r) for r in rows]}

@app.get("/projects", response_class=HTMLResponse)
def projects_page():
    return FileResponse("templates/projects.html")

@app.get("/create_project", response_class=HTMLResponse)
def create_project_page():
    return FileResponse("templates/create_project.html")

@app.post("/api/apply")
def apply_to_project(user_id: str = Form(...), project_id: str = Form(...)):
    conn = get_connection()
    cursor = conn.cursor()

    application_id = str(uuid.uuid4())

    try:
        cursor.execute("""
            INSERT INTO applications (id, user_id, project_id)
            VALUES (?, ?, ?)
        """, (application_id, user_id, project_id))
    except:
        return {"message": "Already applied"}

    conn.commit()
    conn.close()

    return {"message": "Application submitted", "application_id": application_id}
