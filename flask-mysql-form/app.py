from flask import Flask, render_template, request, flash, redirect, url_for
from dotenv import load_dotenv
from db import get_conn

load_dotenv()

app = Flask(__name__)
app.secret_key = "super-secret-key"

@app.get("/")
def home():
    

    return render_template("home.html")

@app.get("/form")
def form_page():
    return render_template("form.html")

@app.post("/submit")
def submit_form():
    # Get form fields (all required)
    print(request)
    full_name = request.form.get("full_name", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()
    address = request.form.get("address", "").strip()
    city = request.form.get("city", "").strip()
    state = request.form.get("state", "").strip()
    country = request.form.get("country", "").strip()
    gender = request.form.get("gender", "").strip()
    date_of_birth = request.form.get("date_of_birth", "").strip()
    postal_code = request.form.get("postal_code", "").strip()
    # Server-side validation (important)
    fields = [full_name,email,phone,address,city,state,country,gender,date_of_birth,postal_code]
    print(full_name,email,phone,address,city,state,country,gender,date_of_birth,postal_code)
    if any(f == "" for f in fields):
        flash("All fields are mandatory. Please fill everything", "warning")
        return redirect(url_for("form_page"))

    #Store the value in the database
    try:
        conn = get_conn()
        cur = conn.cursor()
        statement = """
            INSERT INTO user_forms
            (full_name,email,phone,address,city,state,country,gender,date_of_birth,postal_code)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s);
        """
        cur.execute(statement, (full_name,email,phone,address,city,state,country,gender,date_of_birth,postal_code))
        conn.commit()
        cur.close()
        conn.close()
    except Exception as e:
        #Example duplicate email error 
        flash(f"Error saving data: {str(e)}", "error")
        return redirect(url_for("form_page"))

if __name__ == "__main__":
    app.run(debug=True)