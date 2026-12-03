# SmartEtud — Academic & Student Management System (Flask)

**SmartEtud** (`gestion_etudiant`) is a web application built with **Python Flask** and **MySQL** to centralize student records, professors, courses, grades, Excel bulk imports, PDF report cards, and an academic calendar.

---

## 🎯 Objectives

- Digitize academic administration for higher-education institutions.
- Centralize student, professor, subject, and grade management in a relational MySQL database.
- Automate weighted grade average calculations and PDF bulletin generation.
- Provide bulk Excel (`.xlsx`) import workflows for faster onboarding.

---

## ✨ Features

- **Authentication & User Management** (`auth/`): Login/registration with Werkzeug PBKDF2-SHA256 password hashing and Flask-Login sessions.
- **Dashboard** (`dashboard/`): Academic overview and class performance metrics.
- **Student & Professor Management** (`etudiants/`, `professeur/`): Full CRUD profiles, class assignments, and status tracking.
- **Subjects & Grades** (`matieres/`, `notes/`): Custom coefficients, semesters, automated average/mention calculation, and ReportLab PDF bulletins.
- **Excel Bulk Import** (`import/`): Import students, professors, subjects, and grades from `.xlsx` templates (sample fixtures in `gestion_etudiant/test_files/`).
- **Academic Calendar & Documents** (`calendrier/`, `document/`): Exam schedules and academic document workflows.

---

## 🛠️ Technologies & Tools

- **Backend**: Python 3.10+, Flask 2.3, Flask-SQLAlchemy, Flask-Migrate (Alembic), Flask-Login, Werkzeug
- **Database**: MySQL (`pymysql`)
- **Data & Reporting**: `openpyxl`, `pandas`, `reportlab`
- **Frontend**: Jinja2 templates, HTML5, CSS3, JavaScript, Bootstrap 5

---

## ⚙️ Installation & Execution

1. **Create and activate a virtual environment**:
   ```bash
   cd gestion_etudiant
   python -m venv .venv
   # Windows: .venv\Scripts\activate
   # Linux/macOS: source .venv/bin/activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   pip install pymysql pandas
   ```

3. **Configure environment & database**:
   - Create a MySQL database named `gestion_etudiant`.
   - Set environment variables (see `gestion_etudiant/.env.example`):
     ```bash
     export SECRET_KEY="your-random-secret"
     export DATABASE_URL="mysql+pymysql://root:password@localhost/gestion_etudiant"
     ```
   - Apply Alembic migrations:
     ```bash
     flask db upgrade
     ```

4. **Run the application**:
   ```bash
   python app.py
   ```
   Open `http://127.0.0.1:5000` in your browser.
