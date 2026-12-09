"""
HRM Mini Project: Design a Career Development Roadmap for Employees
--------------------------------------------------------------------
A simple Flask web application that:
  1. Collects employee details (role, skills, experience, career goal, rating)
  2. Identifies skill gaps against role requirements
  3. Recommends training programs to close those gaps
  4. Generates a personalised career roadmap (short / mid / long term)
  5. Tracks progress on roadmap tasks from a dashboard
Author: HRM Mini Project
"""

import json
import os
from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data", "employees.json")

# ---------------------------------------------------------------------------
# 1. KNOWLEDGE BASE: Job roles, required skills and career progression paths
# ---------------------------------------------------------------------------
ROLES_DATA = {
    "Software Engineer": {
        "required_skills": ["Python", "Data Structures & Algorithms",
                             "Git & Version Control", "SQL",
                             "Problem Solving", "Unit Testing"],
        "next_role": "Senior Software Engineer",
    },
    "Senior Software Engineer": {
        "required_skills": ["System Design", "Code Review", "Mentoring",
                             "Cloud Computing (AWS/Azure)", "Microservices",
                             "Agile Methodology"],
        "next_role": "Tech Lead",
    },
    "Tech Lead": {
        "required_skills": ["Team Leadership", "Project Planning",
                             "Architecture Design", "Stakeholder Management",
                             "Risk Management"],
        "next_role": "Engineering Manager",
    },
    "Engineering Manager": {
        "required_skills": ["People Management", "Budgeting", "Hiring",
                             "Strategic Planning", "Cross-team Collaboration"],
        "next_role": None,
    },
    "HR Executive": {
        "required_skills": ["Recruitment", "Onboarding", "HR Policies",
                             "Communication Skills", "MS Excel",
                             "Employee Relations"],
        "next_role": "HR Manager",
    },
    "HR Manager": {
        "required_skills": ["Performance Management",
                             "Talent Acquisition Strategy",
                             "Conflict Resolution", "Labour Law",
                             "HR Analytics", "Leadership"],
        "next_role": "HR Business Partner",
    },
    "HR Business Partner": {
        "required_skills": ["Strategic Planning", "Change Management",
                             "Business Acumen", "Stakeholder Management",
                             "Organizational Development"],
        "next_role": "HR Director",
    },
    "HR Director": {
        "required_skills": ["Executive Leadership", "Workforce Planning",
                             "Policy Making", "Negotiation"],
        "next_role": None,
    },
    "Marketing Associate": {
        "required_skills": ["Content Writing", "Social Media Marketing",
                             "SEO Basics", "Market Research", "MS Excel",
                             "Communication Skills"],
        "next_role": "Marketing Manager",
    },
    "Marketing Manager": {
        "required_skills": ["Campaign Management", "Brand Strategy",
                             "Digital Marketing Analytics",
                             "Budget Management", "Team Leadership"],
        "next_role": "Marketing Director",
    },
    "Marketing Director": {
        "required_skills": ["Business Strategy", "P&L Management",
                             "Executive Communication", "Innovation"],
        "next_role": None,
    },
    "Data Analyst": {
        "required_skills": ["SQL", "Excel", "Data Visualization", "Python",
                             "Statistics", "Communication Skills"],
        "next_role": "Senior Data Analyst",
    },
    "Senior Data Analyst": {
        "required_skills": ["Advanced SQL", "Machine Learning Basics",
                             "Power BI/Tableau", "Business Storytelling",
                             "Mentoring"],
        "next_role": "Data Scientist",
    },
    "Data Scientist": {
        "required_skills": ["Machine Learning", "Python (NumPy/Pandas)",
                             "Statistics", "Model Deployment",
                             "Deep Learning Basics"],
        "next_role": "Senior Data Scientist",
    },
    "Senior Data Scientist": {
        "required_skills": ["MLOps", "Research Leadership",
                             "Advanced Deep Learning", "Mentoring"],
        "next_role": None,
    },
}

# Maps a skill name to a recommended training program title
TRAINING_CATALOG = {
    "Python": "Python Programming Masterclass",
    "Python (NumPy/Pandas)": "Python for Data Science (NumPy & Pandas)",
    "Data Structures & Algorithms": "Data Structures & Algorithms Bootcamp",
    "Git & Version Control": "Git & GitHub Essentials",
    "SQL": "SQL & Database Management Bootcamp",
    "Advanced SQL": "Advanced SQL for Analytics",
    "Problem Solving": "Analytical & Problem-Solving Skills Workshop",
    "Unit Testing": "Software Testing Fundamentals",
    "System Design": "System Design Fundamentals",
    "Code Review": "Effective Code Review Practices",
    "Mentoring": "Mentoring & Coaching Skills Program",
    "Cloud Computing (AWS/Azure)": "Cloud Computing Certification (AWS/Azure)",
    "Microservices": "Microservices Architecture Course",
    "Agile Methodology": "Agile & Scrum Certification",
    "Team Leadership": "Leadership & People Management Program",
    "Project Planning": "Project Management Professional (PMP) Prep",
    "Architecture Design": "Software Architecture Design Course",
    "Stakeholder Management": "Stakeholder Management Workshop",
    "Risk Management": "Risk Management Fundamentals",
    "People Management": "People Management Essentials",
    "Budgeting": "Financial Budgeting for Managers",
    "Hiring": "Strategic Hiring & Interviewing Skills",
    "Strategic Planning": "Strategic Planning Workshop",
    "Cross-team Collaboration": "Cross-Functional Collaboration Workshop",
    "Recruitment": "Recruitment & Talent Sourcing Course",
    "Onboarding": "Employee Onboarding Best Practices",
    "HR Policies": "HR Policy Design Workshop",
    "Communication Skills": "Effective Business Communication",
    "MS Excel": "Advanced MS Excel for Professionals",
    "Employee Relations": "Employee Relations Management",
    "Performance Management": "Performance Management Workshop",
    "Talent Acquisition Strategy": "Talent Acquisition Strategy Program",
    "Conflict Resolution": "Conflict Resolution & Mediation Skills",
    "Labour Law": "Labour Law & Compliance Essentials",
    "HR Analytics": "HR Analytics & Metrics Course",
    "Leadership": "Leadership Development Program",
    "Change Management": "Change Management Certification",
    "Business Acumen": "Business Acumen for HR Professionals",
    "Organizational Development": "Organizational Development Workshop",
    "Executive Leadership": "Executive Leadership Program",
    "Workforce Planning": "Strategic Workforce Planning Course",
    "Policy Making": "Corporate Policy Making Workshop",
    "Negotiation": "Advanced Negotiation Skills",
    "Content Writing": "Content Writing & Copywriting Course",
    "Social Media Marketing": "Social Media Marketing Certification",
    "SEO Basics": "SEO Fundamentals Course",
    "Market Research": "Market Research Methods Workshop",
    "Campaign Management": "Marketing Campaign Management Course",
    "Brand Strategy": "Brand Strategy & Positioning Workshop",
    "Digital Marketing Analytics": "Digital Marketing Analytics Course",
    "Budget Management": "Marketing Budget Management Course",
    "Business Strategy": "Business Strategy Program",
    "P&L Management": "P&L Management for Managers",
    "Executive Communication": "Executive Communication Skills",
    "Innovation": "Innovation & Design Thinking Workshop",
    "Data Visualization": "Data Visualization with Power BI/Tableau",
    "Statistics": "Applied Statistics for Analysts",
    "Machine Learning Basics": "Machine Learning Foundations",
    "Power BI/Tableau": "Power BI & Tableau Certification",
    "Business Storytelling": "Data Storytelling for Business",
    "Machine Learning": "Machine Learning Foundations",
    "Model Deployment": "ML Model Deployment (MLOps Basics)",
    "Deep Learning Basics": "Deep Learning Fundamentals",
    "MLOps": "MLOps in Production Course",
    "Research Leadership": "Research & Innovation Leadership Program",
    "Advanced Deep Learning": "Advanced Deep Learning Specialization",
}


def training_for_skill(skill):
    """Return the recommended training title for a given skill."""
    return TRAINING_CATALOG.get(skill, f"{skill} Skill Development Workshop")


def normalize(skill_list):
    """Lower-case & strip a list of skills for case-insensitive comparison."""
    return {s.strip().lower() for s in skill_list if s.strip()}


# ---------------------------------------------------------------------------
# 2. DATA PERSISTENCE (simple JSON file - no database needed)
# ---------------------------------------------------------------------------
def load_employees():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_employees(employees):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(employees, f, indent=2)


def next_id(employees):
    return (max((e["id"] for e in employees), default=0)) + 1


# ---------------------------------------------------------------------------
# 3. CORE LOGIC: skill gap analysis + roadmap generation
# ---------------------------------------------------------------------------
def generate_roadmap(name, department, current_role, experience, skills_raw,
                      career_goal, performance_rating):
    """Build the full employee record including skill-gap analysis,
    training recommendations, a staged roadmap and trackable tasks."""

    employee_skills = [s.strip() for s in skills_raw.split(",") if s.strip()]
    normalized_emp_skills = normalize(employee_skills)

    role_info = ROLES_DATA.get(current_role, {"required_skills": [], "next_role": None})
    current_required = role_info["required_skills"]

    # Target role = the employee's stated career goal (falls back to the
    # natural next step on the ladder if the goal is not a known role)
    target_role = career_goal if career_goal in ROLES_DATA else role_info.get("next_role")
    next_required = ROLES_DATA.get(target_role, {}).get("required_skills", []) if target_role else []
    role_after_target = ROLES_DATA.get(target_role, {}).get("next_role") if target_role else None

    matched_skills = [s for s in current_required if s.lower() in normalized_emp_skills]
    current_gap = [s for s in current_required if s.lower() not in normalized_emp_skills]
    next_gap = [s for s in next_required if s.lower() not in normalized_emp_skills]

    recommended_trainings = []
    for skill in current_gap + next_gap:
        title = training_for_skill(skill)
        if title not in recommended_trainings:
            recommended_trainings.append(title)

    # Timelines adapt slightly based on performance rating (1-5)
    rating = int(performance_rating)
    short_timeline = "0 - 4 Months" if rating >= 4 else "0 - 6 Months"
    mid_timeline = "4 - 12 Months" if rating >= 4 else "6 - 18 Months"
    long_timeline = "12 - 24 Months" if rating >= 4 else "18 - 36 Months"

    current_match_pct = round((len(matched_skills) / len(current_required)) * 100) if current_required else 100

    roadmap = {
        "short_term": {
            "title": f"Strengthen Core Skills for {current_role}",
            "timeline": short_timeline,
            "goals": [f"Complete training: {training_for_skill(s)}" for s in current_gap] or
                     ["Maintain current skill proficiency and take on new responsibilities"],
        },
        "mid_term": {
            "title": f"Prepare for Promotion to {target_role}" if target_role else "Deepen Domain Expertise",
            "timeline": mid_timeline,
            "goals": ([f"Complete training: {training_for_skill(s)}" for s in next_gap] +
                      ["Take on a stretch project or cross-functional assignment"]) if target_role else
                      ["Take on advanced projects to deepen domain expertise"],
        },
        "long_term": {
            "title": f"Achieve Role: {target_role}" if target_role else "Achieve Domain Mastery",
            "timeline": long_timeline,
            "goals": ([f"Secure promotion to {target_role}"] +
                      ([f"Begin building skills for {role_after_target}"] if role_after_target else [])) if target_role
                      else ["Become a recognised subject-matter expert in the current role"],
        },
    }

    # Flatten into individually trackable tasks (for the progress tracker)
    tasks = []
    tid = 1
    for stage_key in ["short_term", "mid_term", "long_term"]:
        for goal_text in roadmap[stage_key]["goals"]:
            tasks.append({
                "id": tid,
                "stage": stage_key,
                "text": goal_text,
                "done": False,
            })
            tid += 1

    employee = {
        "name": name,
        "department": department,
        "current_role": current_role,
        "experience": experience,
        "skills": employee_skills,
        "career_goal": career_goal,
        "target_role": target_role,
        "performance_rating": rating,
        "current_role_match_pct": current_match_pct,
        "matched_skills": matched_skills,
        "skill_gap": current_gap,
        "next_role_gap": next_gap,
        "recommended_trainings": recommended_trainings,
        "roadmap": roadmap,
        "tasks": tasks,
        "overall_progress_pct": 0,
    }
    return employee


def recalc_progress(employee):
    total = len(employee["tasks"])
    done = sum(1 for t in employee["tasks"] if t["done"])
    employee["overall_progress_pct"] = round((done / total) * 100) if total else 100
    return employee


# ---------------------------------------------------------------------------
# 4. SAMPLE DATA (seeded automatically on first run)
# ---------------------------------------------------------------------------
def seed_sample_data():
    samples = [
        dict(name="Ananya Sharma", department="Engineering", current_role="Software Engineer",
             experience=2, skills_raw="Python, Git & Version Control, Problem Solving",
             career_goal="Senior Software Engineer", performance_rating=4),
        dict(name="Rahul Verma", department="Human Resources", current_role="HR Executive",
             experience=3, skills_raw="Recruitment, Communication Skills, MS Excel",
             career_goal="HR Manager", performance_rating=3),
        dict(name="Priya Nair", department="Marketing", current_role="Marketing Associate",
             experience=1, skills_raw="Content Writing, Social Media Marketing",
             career_goal="Marketing Manager", performance_rating=5),
        dict(name="Karthik Iyer", department="Data & Analytics", current_role="Data Analyst",
             experience=2, skills_raw="SQL, Excel, Statistics",
             career_goal="Data Scientist", performance_rating=4),
    ]
    employees = []
    for i, s in enumerate(samples, start=1):
        emp = generate_roadmap(**s)
        emp["id"] = i
        # Mark a couple of sample tasks as already completed for demo purposes
        if emp["tasks"]:
            emp["tasks"][0]["done"] = True
        emp = recalc_progress(emp)
        employees.append(emp)
    save_employees(employees)
    return employees


# ---------------------------------------------------------------------------
# 5. ROUTES
# ---------------------------------------------------------------------------
@app.route("/")
def index():
    return render_template("index.html", roles=sorted(ROLES_DATA.keys()))


@app.route("/submit", methods=["POST"])
def submit():
    employees = load_employees()

    employee = generate_roadmap(
        name=request.form["name"],
        department=request.form["department"],
        current_role=request.form["current_role"],
        experience=request.form["experience"],
        skills_raw=request.form["skills"],
        career_goal=request.form["career_goal"],
        performance_rating=request.form["performance_rating"],
    )
    employee["id"] = next_id(employees)
    employee = recalc_progress(employee)
    employees.append(employee)
    save_employees(employees)

    return redirect(url_for("roadmap_detail", emp_id=employee["id"]))


@app.route("/dashboard")
def dashboard():
    employees = load_employees()
    return render_template("dashboard.html", employees=employees)


@app.route("/roadmap/<int:emp_id>")
def roadmap_detail(emp_id):
    employees = load_employees()
    employee = next((e for e in employees if e["id"] == emp_id), None)
    if not employee:
        return redirect(url_for("dashboard"))
    return render_template("roadmap.html", e=employee)


@app.route("/update_progress", methods=["POST"])
def update_progress():
    data = request.get_json()
    emp_id = int(data["emp_id"])
    task_id = int(data["task_id"])
    done = bool(data["done"])

    employees = load_employees()
    employee = next((e for e in employees if e["id"] == emp_id), None)
    if not employee:
        return jsonify({"error": "Employee not found"}), 404

    for task in employee["tasks"]:
        if task["id"] == task_id:
            task["done"] = done
            break

    employee = recalc_progress(employee)
    save_employees(employees)
    return jsonify({"overall_progress_pct": employee["overall_progress_pct"]})


@app.route("/reset_sample_data")
def reset_sample_data():
    """Utility route: resets the data file back to the original sample data."""
    seed_sample_data()
    return redirect(url_for("dashboard"))


if __name__ == "__main__":
    if not os.path.exists(DATA_FILE):
        seed_sample_data()
    app.run(debug=True)
