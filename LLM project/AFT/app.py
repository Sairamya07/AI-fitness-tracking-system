import sqlite3
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from ai_fitness import get_fitness_analysis
import os
import re
import secrets

app = Flask(__name__)
app.secret_key = 'super_secret_key_change_in_production'
DB_NAME = 'database.db'

def get_db_connection():
    return sqlite3.connect(DB_NAME, timeout=15)

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            age INTEGER,
            weight REAL,
            height REAL
        )
    ''')
    
    # Add new columns if they do not exist
    try:
        cursor.execute("SELECT goal FROM users LIMIT 1")
    except sqlite3.OperationalError:
        cursor.execute("ALTER TABLE users ADD COLUMN goal TEXT")
        
    try:
        cursor.execute("SELECT fitness_level FROM users LIMIT 1")
    except sqlite3.OperationalError:
        cursor.execute("ALTER TABLE users ADD COLUMN fitness_level TEXT")
        
    try:
        cursor.execute("SELECT reset_token FROM users LIMIT 1")
    except sqlite3.OperationalError:
        cursor.execute("ALTER TABLE users ADD COLUMN reset_token TEXT")

    # Add history table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            steps INTEGER,
            calories INTEGER,
            workout INTEGER,
            water REAL,
            summary TEXT,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')

    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

def is_valid_password(password):
    """
    Checks if password is at least 8 characters, contains one uppercase letter, 
    and one special character.
    """
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False
    return True

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        age = request.form['age']
        weight = request.form['weight']
        height = request.form['height']
        goal = request.form.get('goal', 'General Fitness')
        fitness_level = request.form.get('fitness_level', 'Beginner')
        
        if not is_valid_password(password):
            flash('Password must be at least 8 characters long, contain at least one uppercase letter, and one special character.', 'danger')
            return render_template('signup.html')
        
        hashed_password = generate_password_hash(password)
        
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute('INSERT INTO users (name, email, password, age, weight, height, goal, fitness_level) VALUES (?, ?, ?, ?, ?, ?, ?, ?)',
                           (name, email, hashed_password, age, weight, height, goal, fitness_level))
            conn.commit()
            flash('Signup successful! Please login.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Email already registered.', 'danger')
        finally:
            if 'conn' in locals():
                conn.close()
            
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        conn = get_db_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('SELECT * FROM users WHERE email = ?', (email,))
            user_row = cursor.fetchone()
            
            if user_row:
                # We need to map the columns by name instead of fixed indices 
                # because we just altered the DB to add two new fields at the end.
                # A cleaner approach is row_factory, but we can also use description.
                columns = [column[0] for column in cursor.description]
                user = dict(zip(columns, user_row))
            else:
                user = None
        finally:
            conn.close()
        
        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            session['user_name'] = user['name']
            session['user_age'] = user['age']
            session['user_weight'] = user['weight']
            session['user_goal'] = user.get('goal', 'General Fitness')
            session['user_fitness_level'] = user.get('fitness_level', 'Beginner')
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid email or password', 'danger')
            
    return render_template('login.html')

@app.route('/forgot_password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']
        
        if password != confirm_password:
            flash('Passwords do not match.', 'danger')
            return render_template('forgot_password.html')
            
        if not is_valid_password(password):
            flash('Password must be at least 8 characters long, contain at least one uppercase letter, and one special character.', 'danger')
            return render_template('forgot_password.html')
        
        conn = get_db_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('SELECT id FROM users WHERE email = ?', (email,))
            user = cursor.fetchone()
            if user:
                hashed_password = generate_password_hash(password)
                cursor.execute('UPDATE users SET password = ? WHERE email = ?', (hashed_password, email))
                conn.commit()
                flash('Your password has been reset successfully. Please log in.', 'success')
                return redirect(url_for('login'))
            else:
                flash('No account found with that email address.', 'danger')
        finally:
            conn.close()
            
    return render_template('forgot_password.html')

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('dashboard.html', name=session.get('user_name'))

@app.route('/analyze', methods=['POST'])
def analyze():
    if 'user_id' not in session:
        return redirect(url_for('login'))
        
    steps = request.form['steps']
    calories = request.form['calories']
    workout = request.form['workout']
    water = request.form.get('water', '0') # optional default
    
    age = session.get('user_age', 0)
    weight = session.get('user_weight', 0)
    goal = session.get('user_goal', 'General Fitness')
    fitness_level = session.get('user_fitness_level', 'Beginner')
    
    analysis_result = get_fitness_analysis(age, weight, steps, calories, workout, water, goal, fitness_level)
    session['latest_report'] = analysis_result
    
    # Save to history
    conn = get_db_connection()
    cursor = conn.cursor()
    summary = analysis_result.get('summary', 'Fitness analysis completed.')
    cursor.execute('INSERT INTO history (user_id, steps, calories, workout, water, summary) VALUES (?, ?, ?, ?, ?, ?)',
                   (session['user_id'], steps, calories, workout, water, summary))
    conn.commit()
    conn.close()
    
    return redirect(url_for('report'))

@app.route('/report')
def report():
    if 'user_id' not in session:
        return redirect(url_for('login'))
        
    report_data = session.get('latest_report')
    if not report_data:
        return redirect(url_for('dashboard'))
        
    return render_template('report.html', report=report_data)

@app.route('/history')
def history():
    if 'user_id' not in session:
        return redirect(url_for('login'))
        
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM history WHERE user_id = ? ORDER BY date DESC', (session['user_id'],))
    
    # Map row columns
    columns = [column[0] for column in cursor.description]
    history_records = [dict(zip(columns, row)) for row in cursor.fetchall()]
    conn.close()
    
    return render_template('history.html', name=session.get('user_name'), history=history_records)

@app.route('/history/delete/<int:history_id>', methods=['POST'])
def delete_history(history_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
        
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM history WHERE id = ? AND user_id = ?', (history_id, session['user_id']))
    conn.commit()
    conn.close()
    
    flash('History record deleted.', 'success')
    return redirect(url_for('history'))

@app.route('/settings', methods=['GET', 'POST'])
def settings():
    if 'user_id' not in session:
        return redirect(url_for('login'))
        
    if request.method == 'POST':
        email = request.form.get('email')
        age = request.form.get('age')
        weight = request.form.get('weight')
        height = request.form.get('height')
        goal = request.form.get('goal')
        fitness_level = request.form.get('fitness_level')
        
        conn = get_db_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('''
                UPDATE users 
                SET email = ?, age = ?, weight = ?, height = ?, goal = ?, fitness_level = ?
                WHERE id = ?
            ''', (email, age, weight, height, goal, fitness_level, session['user_id']))
            conn.commit()
            
            session['user_age'] = age
            session['user_weight'] = weight
            session['user_goal'] = goal
            session['user_fitness_level'] = fitness_level
            
            flash('Settings updated successfully!', 'success')
        except sqlite3.IntegrityError:
            flash('Email already registered by another account.', 'danger')
        finally:
            conn.close()
            
        return redirect(url_for('settings'))
        
    # Get current user details
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE id = ?', (session['user_id'],))
    user_row = cursor.fetchone()
    columns = [column[0] for column in cursor.description]
    user = dict(zip(columns, user_row))
    conn.close()
    
    return render_template('settings.html', name=session.get('user_name'), user=user)

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)
