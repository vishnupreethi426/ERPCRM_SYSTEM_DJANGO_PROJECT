# ERPCRM_SYSTEM_DJANGO_PROJECT
# ERP + CRM Admin & Compliance System

A modern Django-based **Admin & Compliance** module designed for ERP and CRM systems. It provides robust Role-Based Access Control (RBAC), multi-stage approval workflows, document management with e-signature tracking, automatic database audit logs, compliance reporting, and interactive API documentation.

---

## 🚀 Tech Stack

- **Backend Framework**: Django 5.2.7
- **API Framework**: Django REST Framework (DRF) 3.16.1
- **API Documentation**: Swagger / OpenAPI (via `drf-yasg` 1.21.11)
- **Database**: SQLite (built-in file-based relational database)
- **Programming Language**: Python 3.13
- **Frontend UI**: Responsive HTML5 & CSS (Vanilla CSS, modern flexbox design)

---

## 📋 Features & Component Details

### 1. Role-Based Access Control (RBAC)
- **Role**: Custom role definition (e.g., Admin, Compliance Officer, Manager, Auditor).
- **Access Policy**: Maps roles to specific system modules and permission levels (e.g., READ, WRITE).

### 2. Document Management
- **Document**: Standardized storage for corporate documents, tracking files, descriptions, upload metadata, signature status (`Unsigned`/`Signed`), and signature verification URLs.

### 3. Approval Workflows
- **Approval Workflow**: Pipeline definitions for routing documents through approval procedures.
- **Approval Request**: Individual request tracking of a document's journey through its designated workflow.

### 4. Audit & Compliance
- **Audit Log**: Automated auditing. Every creation, modification, or deletion (POST, PUT, DELETE HTTP requests) is captured with full context (user, action, timestamp, modified fields) via `AuditLogMiddleware` and stored for accountability.
- **Compliance Report**: Structured tracking of reports and compliance audits with custom statuses.

### 5. Developer & Admin Tools
- **Interactive Swagger Documentation**: A built-in OpenAPI interactive UI for quick endpoint testing.
- **Django Admin Console**: Complete management panel out of the box.

---

## 📂 Project Structure

```text
erpcrm_system/
│
├── admin_compliance/          # Main application module
│   ├── api/                   # REST API layer (serializers, views, URLs)
│   ├── migrations/            # Database schema migrations
│   ├── templates/             # HTML templates (dashboard.html)
│   ├── admin.py               # Django Admin registration
│   ├── middleware.py          # AuditLogMiddleware (logs mutations)
│   ├── models.py              # Core database models (Role, Document, etc.)
│   └── views.py               # View controllers (renders Web Dashboard)
│
├── erpcrm_system/             # Project-level configuration
│   ├── settings.py            # Global settings (apps, middlewares, db config)
│   ├── urls.py                # Root routing config (routes /api, /swagger, /admin)
│   └── wsgi.py / asgi.py      # WSGI/ASGI application gateways
│
├── media/                     # Uploaded documents directory
├── venv/                      # Python virtual environment
├── db.sqlite3                 # Local SQLite database
└── manage.py                  # Django administrative command-line utility
```

---

## 🛠️ How to Run the Project

Follow these steps to run the application locally on Windows:

### 1. Prerequisites
Ensure you have Python 3.13 installed.

### 2. Activate the Virtual Environment
Open PowerShell or Command Prompt in the project root directory and run:
```powershell
# Windows PowerShell
.\venv\Scripts\Activate.ps1

# Windows Command Prompt
.\venv\Scripts\activate.bat
```

### 3. Install Dependencies (If needed)
The required dependencies are already installed in the virtual environment. If you ever need to restore them, run:
```bash
pip install Django djangorestframework drf-yasg django-cors-headers pillow python-dotenv PyYAML sqlparse
```

### 4. Database Setup & Migrations
All migrations are already applied to `db.sqlite3`. To double-check or update the schema:
```bash
python manage.py migrate
```

### 5. Start the Development Server
Run the following command to boot up the Django server:
```bash
python manage.py runserver
```

By default, the server will start at: **`http://127.0.0.1:8000/`**

---

## 🔗 Accessible URLs & Endpoints

Once the server is running, you can access the following services in your browser:

- **Dashboard**: `http://127.0.0.1:8000/`  
  *A clean, responsive dashboard showing metric cards (Total Roles, Total Approvals, Pending Approvals, Documents, Compliance Reports).*
  
- **Interactive API Swagger Docs**: `http://127.0.0.1:8000/swagger/`  
  *Complete API spec for testing all endpoints (GET, POST, PUT, DELETE) dynamically.*
  
- **Django Admin Console**: `http://127.0.0.1:8000/admin/`  
  *Standard Django admin dashboard for model inspection and direct data manipulation.*

- **REST API Entrypoint**: `http://127.0.0.1:8000/api/`  
  *Available API endpoints:*
  - `/api/roles/`
  - `/api/policies/`
  - `/api/documents/`
  - `/api/audit-logs/`
  - `/api/reports/`
  - `/api/workflows/`
  - `/api/approval-requests/`

---

## ⚠️ Notes for Developers

- **Mutations Logging**: The application captures all data modifications (POST, PUT, DELETE requests) automatically via custom middleware and logs them to the `AuditLog` table.
- **Approval Logic Notice**: The `approve` action in `ApprovalRequestViewSet` (defined in `admin_compliance/api/views.py`) references `req.workflow.steps` and `req.current_step`. Note that these fields are not defined in the current database model or migrations, and calling this endpoint will result in an `AttributeError` at runtime unless the schema is updated to support step-by-step approvals.

Output:
Dashboard:
<img width="1918" height="971" alt="image" src="https://github.com/user-attachments/assets/26d99bd7-a487-4976-b850-cd1dc9f46ffd" />
Admin module output:
<img width="1918" height="963" alt="image" src="https://github.com/user-attachments/assets/44da2e6d-ef2b-4e9c-8060-3704c390082d" />
<img width="1905" height="916" alt="image" src="https://github.com/user-attachments/assets/e70dfcb5-28bd-4956-aa00-4386a0c82264" />
<img width="1906" height="910" alt="image" src="https://github.com/user-attachments/assets/31b8f73a-6743-4aea-895b-65e008dafec2" />
