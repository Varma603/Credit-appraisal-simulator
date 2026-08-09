from flask import Flask, request, redirect
import sqlite3
app = Flask(__name__)
conn = sqlite3.connect("credit.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER, 
    salary REAL,
    cibil INTEGER
)
""")

conn.commit()
conn.close()
# ---------------- HOME PAGE ----------------
@app.route("/")
def home():
    return """
<!DOCTYPE html>
<html>
<head>
<title>Credit Appraisal Simulator</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">

</head>

<body class="bg-light">
<div class="container mt-5">
<h1>🏦 Credit Appraisal Simulator</h1>
<hr>

<div class="row mt-4 g-2">

    <div class="col-md-2">
        <a href="/customer" class="btn btn-success w-100 p-3">
            ➕ Add Customer
        </a>
    </div>

    <div class="col-md-2">
        <a href="/customers" class="btn btn-info w-100 p-3">
            👥 View Customers
        </a>
    </div>

    <div class="col-md-2">
        <a href="/emi" class="btn btn-warning w-100 p-3">
            💰 EMI Calculator
        </a>
    </div>

    <div class="col-md-2">
        <a href="/cibil" class="btn btn-dark w-100 p-3">
            📊 CIBIL Check
        </a>
    </div>

    <div class="col-md-2">
        <a href="/decision" class="btn btn-danger w-100 p-3">
            ✅ Credit Decision
        </a>
    </div>

    <div class="col-md-2">
        <a href="/dashboard" class="btn btn-primary w-100 p-3">
            📈 Dashboard
        </a>
    </div>

</div>











</div>
</body>
</html>
"""
@app.route("/cibil", methods=["GET", "POST"])
def cibil():

    if request.method == "POST":
        score = int(request.form["score"])

        if score >= 750:
            result = "Excellent - Loan Approval Chances are Very High"
        elif score >= 700:
            result = "Good - Loan Approval Chances are High"
        elif score >= 650:
            result = "Average - Additional Verification May Be Required"
        else:
            result = "Poor - Loan May Be Rejected"

        return f"""
        <h2>CIBIL Check Result</h2>

        <h3>Your Score: {score}</h3>

        <h3>{result}</h3>

        <br>
        <a href="/cibil">Check Again</a>

        <br><br>
        <a href="/">⬅ Back to Home</a>
        """

    return """
    <h2>CIBIL Score Checker</h2>

    <form method="POST">

    Enter CIBIL Score:<br>
    <input type="number" name="score"><br><br>

    <input type="submit" value="Check CIBIL">

    </form>

    <br>
    <a href="/">⬅ Back to Home</a>
    """
@app.route("/decision", methods=["GET", "POST"])
def decision():

    if request.method == "POST":

        cibil = int(request.form["cibil"])
        salary = float(request.form["salary"])
        loan = float(request.form["loan"])

        # Calculate maximum eligible loan
        if cibil >= 750:
            max_loan = salary * 60
        elif cibil >= 700:
            max_loan = salary * 48
        elif cibil >= 650:
            max_loan = salary * 36
        else:
            max_loan = 0

        # Loan decision
        if cibil >= 750 and salary >= 50000 and loan <= max_loan:
            result = "✅ LOAN APPROVED"

        elif cibil >= 700 and salary >= 30000 and loan <= max_loan:
            result = "🟡 LOAN NEEDS MANAGER REVIEW"

        else:
            result = "❌ LOAN REJECTED"

        return f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Credit Decision</title>
        </head>

        <body>

            <h2>Credit Decision</h2>

            <h3>{result}</h3>

            <p>
                <b>Maximum Eligible Loan:</b>
                ₹{max_loan:,.2f}
            </p>

            <br>

            <a href="/decision">Check Again</a>

            <br><br>

            <a href="/">⬅ Back to Home</a>

        </body>
        </html>
        """

    return """
    <!DOCTYPE html>
    <html>

    <head>
        <title>Credit Decision</title>
    </head>

    <body>

        <h2>Credit Decision System</h2>

        <form method="POST">

            CIBIL Score:<br>
            <input type="number" name="cibil" required>

            <br><br>

            Monthly Salary:<br>
            <input type="number" name="salary" required>

            <br><br>

            Loan Amount:<br>
            <input type="number" name="loan" required>

            <br><br>

            <input type="submit" value="Check Decision">

        </form>

        <br>

        <a href="/">⬅ Back to Home</a>

    </body>
    </html>
    """
# ---------------- CUSTOMER PAGE ----------------
@app.route("/customer", methods=["GET", "POST"])
def customer():

    if request.method == "POST":

        name = request.form["name"]
        age = request.form["age"]
        salary = request.form["salary"]
        cibil = request.form["cibil"]

        conn = sqlite3.connect("credit.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO customers (name, age, salary, cibil) VALUES (?, ?, ?, ?)",
            (name, age, salary, cibil)
        )

        conn.commit()
        conn.close()

        return f"""
<!DOCTYPE html>
<html>
<head>
<title>Customer Saved</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
</head>

<body class="bg-light">

<div class="container mt-5">

<div class="alert alert-success">
<h2>✅ Customer Saved Successfully</h2>
</div>

<table class="table table-bordered table-striped">
<tr>
<th>Name</th>
<td>{name}</td>
</tr>

<tr>
<th>Age</th>
<td>{age}</td>
</tr>

<tr>
<th>Salary</th>
<td>₹ {salary}</td>
</tr>

<tr>
<th>CIBIL</th>
<td>{cibil}</td>
</tr>
</table>

<a href="/customer" class="btn btn-success">Add Another Customer</a>

<a href="/" class="btn btn-secondary">Back to Home</a>

</div>

</body>
</html>
"""

    return """
    <h2>Customer Details</h2>

    <form method="POST">

    Name:<br>
    <input type="text" name="name"><br><br>

    Age:<br>
    <input type="number" name="age"><br><br>

    Monthly Salary:<br>
    <input type="number" name="salary"><br><br>

    CIBIL Score:<br>
    <input type="number" name="cibil"><br><br>

    <input type="submit" value="Save Customer">

    </form>

    <br>

    <a href="/">⬅ Back to Home</a>
    """

# ---------------- LOAN PAGE ----------------
@app.route("/loan", methods=["GET", "POST"])
def loan():

    if request.method == "POST":

        name = request.form["name"]
        salary = int(request.form["salary"])
        cibil = int(request.form["cibil"])

        if salary >= 30000 and cibil >= 700:
            result = "✅ Loan Approved"
        else:
            result = "❌ Loan Rejected"

        return f"""
        <h2>Loan Result</h2>

        <p><b>Name:</b> {name}</p>
        <p><b>Salary:</b> ₹{salary}</p>
        <p><b>CIBIL:</b> {cibil}</p>

        <h2>{result}</h2>

        <a href="/">⬅️ Back to Home</a>
        """

    return """
    <h2>Loan Eligibility</h2>

    <form method="POST">

    Name:<br>
    <input type="text" name="name"><br><br>

    Monthly Salary:<br>
    <input type="number" name="salary"><br><br>

    CIBIL Score:<br>
    <input type="number" name="cibil"><br><br>

    <input type="submit" value="Check Eligibility">

    </form>

    <br>

    <a href="/">⬅️ Back to Home</a>
    """
@app.route("/emi", methods=["GET", "POST"])
def emi():

    if request.method == "POST":
        loan = float(request.form["loan"])
        rate = float(request.form["rate"])
        years = int(request.form["years"])

        monthly_rate = rate / (12 * 100)
        months = years * 12

        emi = (loan * monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)

        return f"""
        <h2>EMI Calculator</h2>

        <p><b>Monthly EMI:</b> ₹{emi:.2f}</p>

        <br>
        <a href="/emi">Calculate Again</a>
        <br><br>
        <a href="/">⬅ Back to Home</a>
        """

    return """
    <h2>EMI Calculator</h2>

    <form method="POST">

    Loan Amount:<br>
    <input type="number" name="loan"><br><br>

    Interest Rate (% per year):<br>
    <input type="number" step="0.01" name="rate"><br><br>

    Loan Tenure (Years):<br>
    <input type="number" name="years"><br><br>

    <input type="submit" value="Calculate EMI">

    </form>

    <br>
    <a href="/">⬅ Back to Home</a>
    """
# ---------------- RUN ApP ----------------
@app.route("/customers")
def customers():

    conn = sqlite3.connect("credit.db")
    cursor = conn.cursor()

    search = request.args.get("search", "")

    cursor.execute(
        "SELECT id, name, age, salary, cibil FROM customers WHERE name LIKE ?",
        ('%' + search + '%',)
    )

    data = cursor.fetchall()
    conn.close()

    html = """
<!DOCTYPE html>
<html>
<head>
<title>Saved Customers</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
</head>

<body class="bg-light">

<div class="container mt-5">

<h2 class="text-primary text-center mb-4">📋 Saved Customers</h2>

<form method="GET" class="mb-3">
    <input type="text"
           name="search"
           class="form-control"
           placeholder="Search by Customer Name"
           value="{0}">
</form>

<table class="table table-bordered table-hover table-striped">
<thead class="table-dark">
<tr>
<th>ID</th>
<th>Name</th>
<th>Age</th>
<th>Salary</th>
<th>CIBIL</th>
<th>Edit</th>
<th>Delete</th>
</tr>
</thead>
<tbody>
""".format(search)

    for row in data:
        html += f"""
<tr>
<td>{row[0]}</td>
<td>{row[1]}</td>
<td>{row[2]}</td>
<td>{row[3]}</td>
<td>{row[4]}</td>

<td>
<a href="/edit/{row[0]}" class="btn btn-warning btn-sm">
Edit
</a>
</td>

<td>
<a href="/delete/{row[0]}" class="btn btn-danger btn-sm">
Delete
</a>
</td>

</tr>
"""

    html += """
</tbody>
</table>

<a href="/" class="btn btn-secondary">
⬅ Back to Home
</a>

</div>

</body>
</html>
"""

    return html   
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    conn = sqlite3.connect("credit.db")
    cursor = conn.cursor()

    if request.method == "GET":
        cursor.execute(
            "SELECT name, age, salary, cibil FROM customers WHERE id=?",
            (id,)
        )
        customer = cursor.fetchone()

        return f"""
<h2>Edit Customer</h2>

<form method="POST">

Name:<br>
<input type="text" name="name" value="{customer[0]}"><br><br>

Age:<br>
<input type="number" name="age" value="{customer[1]}"><br><br>

Salary:<br>
<input type="number" name="salary" value="{customer[2]}"><br><br>

CIBIL:<br>
<input type="number" name="cibil" value="{customer[3]}"><br><br>

<input type="submit" value="Update Customer">

</form>

<br>

<a href="/customers">Back</a>
"""

    else:
        name = request.form["name"]
        age = request.form["age"]
        salary = request.form["salary"]
        cibil = request.form["cibil"]

        cursor.execute(
            "UPDATE customers SET name=?, age=?, salary=?, cibil=? WHERE id=?",
            (name, age, salary, cibil, id)
        )
        conn.commit()
        conn.close()

        return redirect("/customers")

    # ---------------- DASHBOARD ----------------

@app.route("/dashboard")
def dashboard():

    conn = sqlite3.connect("credit.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM customers")
    total_customers = cursor.fetchone()[0]

    cursor.execute("SELECT AVG(salary) FROM customers")
    avg_salary = cursor.fetchone()[0] or 0

    cursor.execute("SELECT AVG(cibil) FROM customers")
    avg_cibil = cursor.fetchone()[0] or 0

    conn.close()

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Dashboard</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    </head>

    <body class="bg-light">

    <div class="container mt-5">

        <h2 class="text-primary text-center mb-4">
            📊 Credit Appraisal Dashboard
        </h2>

        <div class="row g-4">

            <div class="col-md-4">
                <div class="card shadow text-center p-4">
                    <h5>Total Customers</h5>
                    <h2>{total_customers}</h2>
                </div>
            </div>

            <div class="col-md-4">
                <div class="card shadow text-center p-4">
                    <h5>Average Salary</h5>
                    <h2>₹{avg_salary:,.2f}</h2>
                </div>
            </div>

            <div class="col-md-4">
                <div class="card shadow text-center p-4">
                    <h5>Average CIBIL</h5>
                    <h2>{avg_cibil:.0f}</h2>
                </div>
            </div>

        </div>

        <br>

        <a href="/" class="btn btn-secondary">
            ⬅ Back to Home
        </a>

    </div>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)