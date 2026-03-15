import os

folders = [
"backend",
"backend/api",
"backend/models",
"backend/services",
"backend/utils",
"backend/database",

"ml_engine",

"frontend",
"frontend/public",
"frontend/src",
"frontend/src/components",
"frontend/src/pages",
"frontend/src/services",

"data",
"resumes"
]

files = [
"backend/main.py",
"backend/database/db.py",

"backend/models/user.py",
"backend/models/job.py",
"backend/models/application.py",

"backend/api/auth.py",
"backend/api/jobs.py",
"backend/api/applications.py",

"backend/services/matching.py",
"backend/services/resume_parser.py",

"ml_engine/train_model.py",

"frontend/src/App.js",
"frontend/src/index.js"
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)

for file in files:
    open(file, "w").close()

print("Full project structure created")