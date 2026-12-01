import os
from flask import Flask, render_template
import data
import services_data

app = Flask(__name__)

# (endpoint, label) — endpoint = view function name
PAGES = [("home", "Home"), ("about", "About Me"), ("skills", "Skills"),
         ("projects", "Projects"), ("services", "Services"),
         ("achievements", "Achievements"), ("contact", "Contact")]

# lets templates skip images that don't exist yet (also keeps the static build from failing)
app.jinja_env.globals["exists"] = lambda rel: os.path.exists(os.path.join(app.static_folder, rel))


def show(name, **ctx):
    return render_template(f"{name}.html", page=name, pages=PAGES, p=data.PROFILE, **ctx)


@app.route("/")
def home(): return show("home")

@app.route("/about/")
def about(): return show("about")

@app.route("/skills/")
def skills():
    used = {}   # skill -> projects that list it (shown under each skill bar)
    for pr in data.PROJECTS:
        for s in pr.get("skills", []):
            used.setdefault(s, []).append(pr["title"])
    return show("skills", groups=data.SKILLS, used=used)

@app.route("/projects/")
def projects(): return show("projects", projects=data.PROJECTS)

@app.route("/services/")
def services(): return show("services", services=services_data.SERVICES)

@app.route("/achievements/")
def achievements(): return show("achievements", certs=data.CERTS, awards=data.AWARDS)

@app.route("/contact/")
def contact(): return show("contact")


if __name__ == "__main__":
    app.run(debug=True)
