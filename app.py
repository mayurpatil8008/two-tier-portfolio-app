from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mysqldb import MySQL
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

# ── MySQL Configuration ──────────────────────────────────────────────────────
app.config['MYSQL_HOST']     = os.environ.get('MYSQL_HOST', 'localhost')
app.config['MYSQL_USER']     = os.environ.get('MYSQL_USER', 'root')
app.config['MYSQL_PASSWORD'] = os.environ.get('MYSQL_PASSWORD', 'yourpassword')
app.config['MYSQL_DB']       = os.environ.get('MYSQL_DB', 'portfolio_db')
app.config['MYSQL_CURSORCLASS'] = 'DictCursor'

mysql = MySQL(app)


# ── Routes ───────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    cur = mysql.connection.cursor()

    cur.execute("SELECT * FROM projects ORDER BY created_at DESC LIMIT 6")
    projects = cur.fetchall()

    cur.execute("SELECT * FROM skills ORDER BY category, name")
    skills = cur.fetchall()

    cur.close()
    return render_template('index.html', projects=projects, skills=skills)


@app.route('/projects')
def projects():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM projects ORDER BY created_at DESC")
    projects = cur.fetchall()
    cur.close()
    return render_template('projects.html', projects=projects)


@app.route('/project/<int:project_id>')
def project_detail(project_id):
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM projects WHERE id = %s", (project_id,))
    project = cur.fetchone()
    cur.close()
    if not project:
        return "Project not found", 404
    return render_template('project_detail.html', project=project)


@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name    = request.form.get('name', '').strip()
        email   = request.form.get('email', '').strip()
        message = request.form.get('message', '').strip()

        if not name or not email or not message:
            flash('All fields are required.', 'error')
            return redirect(url_for('contact'))

        cur = mysql.connection.cursor()
        cur.execute(
            "INSERT INTO messages (name, email, message) VALUES (%s, %s, %s)",
            (name, email, message)
        )
        mysql.connection.commit()
        cur.close()

        flash('Message sent! I\'ll get back to you soon.', 'success')
        return redirect(url_for('contact'))

    return render_template('contact.html')


if __name__ == '__main__':
    app.run(debug=True)
