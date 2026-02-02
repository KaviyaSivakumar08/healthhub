from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "health_secret_key"

def get_db():
    conn = sqlite3.connect('symptoms.db')
    conn.row_factory = sqlite3.Row
    return conn

# ---------------- LOGIN ----------------
@app.route('/', methods=['GET', 'POST'])
def login():
    msg = ""
    if request.method == 'POST':
        if request.form['username'] == 'admin' and request.form['password'] == '1234':
            session['user'] = 'admin'
            return redirect('/dashboard')
        else:
            msg = "Invalid username or password"
    return render_template('login.html', msg=msg)

# ---------------- DASHBOARD ----------------
@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect('/')
    return render_template('dashboard.html')

# ---------------- LOG HEALTH ----------------
@app.route('/log_health', methods=['GET', 'POST'])
def log_health():
    if 'user' not in session:
        return redirect('/')
    if request.method == 'POST':
        conn = get_db()
        conn.execute(
            "INSERT INTO health_data (date, bp, sugar, notes) VALUES (?, ?, ?, ?)",
            (
                request.form['date'],
                request.form['bp'],
                request.form['sugar'],
                request.form['notes']
            )
        )
        conn.commit()
        conn.close()
        return redirect('/history')
    return render_template('log_health.html')

# ---------------- HISTORY ----------------
@app.route('/history')
def history():
    if 'user' not in session:
        return redirect('/')
    conn = get_db()
    data = conn.execute("SELECT * FROM health_data ORDER BY date").fetchall()
    conn.close()
    return render_template('history.html', data=data)

# ---------------- ANALYTICS ----------------
@app.route('/analytics')
def analytics():
    if 'user' not in session:
        return redirect('/')
    conn = get_db()
    rows = conn.execute("SELECT date, bp, sugar FROM health_data").fetchall()
    conn.close()

    dates = [r['date'] for r in rows]
    bp = [r['bp'] for r in rows]
    sugar = [r['sugar'] for r in rows]

    return render_template('analytics.html', dates=dates, bp=bp, sugar=sugar)

# ---------------- LOGOUT ----------------
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)
