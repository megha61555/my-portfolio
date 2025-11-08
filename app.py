from flask import Flask, render_template, jsonify, request, redirect, url_for
import mysql.connector
from flask_mail import Mail, Message

app = Flask(__name__)

# ---------- Email Configuration ----------
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'megha61555@gmail.com'
app.config['MAIL_PASSWORD'] = 'vlqwxmhjnndahulx'  # App password
mail = Mail(app)

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Megha@1995",
        database="port_db",
        auth_plugin='mysql_native_password'
    )

@app.route('/')
def index():
    return render_template('index.html', title='Home')

@app.route('/about')
def about():
    return render_template('about.html', title='About')

@app.route('/projects')
def projects():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM projects")
    projects = cursor.fetchall()
    cursor.close()
    db.close()
    return render_template('projects.html', title='Projects', projects=projects)

@app.route('/api/projects')
def get_projects_json():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM projects")
    projects = cursor.fetchall()
    cursor.close()
    db.close()
    return jsonify(projects)

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        message = request.form["message"]

        # Save to MySQL
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("INSERT INTO contacts (name, email, message) VALUES (%s, %s, %s)", (name, email, message))
        db.commit()
        cursor.close()
        db.close()

        # Send Email
        msg = Message(
            subject=f"New Portfolio Message from {name}",
            sender=email,
            recipients=['megha61555@gmail.com'],
            body=f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}"
        )
        mail.send(msg)

        # Redirect to Thank You Page
        return redirect(url_for('thank_you'))

    return render_template("contact.html", title="Contact")

@app.route('/thank-you')
def thank_you():
    return render_template('thank_you.html', title='Thank You')

if __name__ == '__main__':
    app.run(debug=True)


