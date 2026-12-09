# HRM Mini Project: Design a Career Development Roadmap for Employees

A simple Flask web application that generates a personalised career
development roadmap for employees based on their current role, skills,
experience, career goal and performance rating.

## Features
- Employee input form (role, skills, experience, career goal, rating)
- Automatic skill-gap analysis against role requirements
- Training program recommendations
- Personalised roadmap: short-term / mid-term / long-term goals with timelines
- HR dashboard with all employees and progress bars
- Interactive progress tracker (tick off completed goals, updates live)
- Preloaded sample employee data

## Tech Stack
- Backend: Python, Flask
- Frontend: HTML, CSS, JavaScript (Jinja2 templates)
- Storage: a simple JSON file (`data/employees.json`) — no database setup needed

## Folder Structure
```
career_roadmap/
├── app.py                  # Flask app + roadmap generation logic
├── requirements.txt
├── data/
│   └── employees.json      # sample + submitted employee records
├── templates/
│   ├── base.html
│   ├── index.html           # employee input form
│   ├── dashboard.html       # HR dashboard
│   └── roadmap.html         # individual roadmap + progress tracker
└── static/
    ├── css/style.css
    └── js/script.js
```

## How to Run in VS Code (Step by Step)

1. **Install Python** (3.8 or above) if not already installed, and check "Add Python to PATH" during installation.

2. **Open the project folder in VS Code**
   - Launch VS Code → `File > Open Folder` → select the `career_roadmap` folder.

3. **Open a terminal in VS Code**
   - Menu: `Terminal > New Terminal` (or `` Ctrl+` ``).

4. **(Recommended) Create a virtual environment**
   ```bash
   python -m venv venv
   ```
   Activate it:
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`

5. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

6. **Run the application**
   ```bash
   python app.py
   ```
   You should see output similar to:
   ```
   * Running on http://127.0.0.1:5000
   ```

7. **Open the app in your browser**
   - Go to `http://127.0.0.1:5000`
   - Sample employees are seeded automatically the first time you run it.

8. **Use the app**
   - Click **New Employee** to add an employee and generate their roadmap.
   - Click **Dashboard** to see all employees and their progress.
   - Click **View Roadmap** on any employee to see their full roadmap and
     tick off completed tasks in the Progress Tracker.

9. **Stop the server**
   - Go back to the VS Code terminal and press `Ctrl + C`.

## Resetting Sample Data
Visit `http://127.0.0.1:5000/reset_sample_data` in your browser to restore
the original 4 sample employees (this clears any employees you added).

## Notes for Presentation
- No external database or API key is required — everything runs locally.
- All logic (skill-gap detection, training mapping, roadmap generation) is
  in `app.py` under clearly commented sections for easy walkthrough.
