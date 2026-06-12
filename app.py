# =========================================================
# VERCEL SERVERLESS COMPATIBILITY PATCH ENGINE (MUST BE FIRST)
# =========================================================
import pymysql
pymysql.install_as_MySQLdb()

import os
from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from flask_mail import Mail, Message

app = Flask(__name__)

# =========================================================
# APPLICATION SECURITY AND UTILITY ENVIRONMENT SYSTEM SETTINGS
# =========================================================
app.secret_key = os.environ.get('FLASK_SECRET_KEY', 'auramarine_secure_vault_token_2026')

# Secure Fail-safe Cloud Database Connection Configuration
app.config['MYSQL_HOST'] = os.environ.get('MYSQL_HOST', 'localhost')
app.config['MYSQL_USER'] = os.environ.get('MYSQL_USER', 'root')
app.config['MYSQL_PASSWORD'] = os.environ.get('MYSQL_PASSWORD', '123456')
app.config['MYSQL_DB'] = os.environ.get('MYSQL_DB', 'auramarine_db')

# Secure Production Mail Server Routing (Gmail SMTP Engine Setup)
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'subiksha1403@gmail.com'
app.config['MAIL_PASSWORD'] = 'pndu wzmo ogff xshz'  # Authorized 16-character application token
app.config['MAIL_DEFAULT_SENDER'] = 'subiksha1403@gmail.com'

mail = Mail(app)

# Database connectivity cursor helper function
def get_db_connection():
    return pymysql.connect(
        host=app.config['MYSQL_HOST'],
        user=app.config['MYSQL_USER'],
        password=app.config['MYSQL_PASSWORD'],
        database=app.config['MYSQL_DB'],
        cursorclass=pymysql.cursors.DictCursor
    )

# =========================================================
# PLATFORM ENTRY CHANNELS & INTERFACE ROUTING
# =========================================================

@app.route('/')
def index():
    """Renders the Core Catalog Interface sourcing live records from the DB."""
    try:
        connection = get_db_connection()
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM products")
            fish_dataset = cursor.fetchall()
        connection.close()
    except Exception as error:
        print(f"Database connectivity fallback active: {error}")
        fish_dataset = []  # Safeguard array template initialization if database is booting
        
    return render_template('index.html', products=fish_dataset)

@app.route('/auth')
def auth_node():
    """Renders the account onboarding/login node console."""
    return render_template('auth.html')

@app.route('/checkout')
def checkout_invoice_terminal():
    """Renders the secure purchase cart billing dashboard view."""
    if 'user_id' not in session:
        flash("🔒 Authorization checkpoint encountered. Accessing the checkout deck requires enrollment.", "danger")
        return redirect(url_for('auth_node'))
    return render_template('checkout.html')

# =========================================================
# CORE TRANSACTION ACTION ENDPOINTS (SIGN IN / REGISTRATION)
# =========================================================

@app.route('/login', methods=['POST'])
def process_login():
    email = request.form.get('email')
    password = request.form.get('password')
    
    connection = get_db_connection()
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM users WHERE email = %s AND password = %s", (email, password))
        account = cursor.fetchone()
    connection.close()
    
    if account:
        session['user_id'] = account['id']
        session['username'] = account['fullname']
        flash("SUCCESS_LOGIN", "success")
        return redirect(url_for('index'))
    else:
        flash("❌ Identity authentication rejected. Check credential strings and retry.", "danger")
        return redirect(url_for('auth_node'))

@app.route('/register', methods=['POST'])
def process_registration():
    fullname = request.form.get('fullname')
    email = request.form.get('email')
    password = request.form.get('password')
    
    try:
        connection = get_db_connection()
        with connection.cursor() as cursor:
            # Inserts account with standard 0 (unverified status) for active simulation tracking
            cursor.execute(
                "INSERT INTO users (fullname, email, password, is_verified) VALUES (%s, %s, %s, 0)",
                (fullname, email, password)
            )
        connection.commit()
        connection.close()
        
        flash("⚙️ Profile node initialized! Log in to test user security flows.", "success")
    except Exception:
        flash("⚠️ Encryption anomaly. This endpoint alias or mail handle might already be registered.", "danger")
        
    return redirect(url_for('auth_node'))

@app.route('/logout')
def terminate_session():
    session.clear()
    return redirect(url_for('index'))

# =========================================================
# SYSTEM TELEMETRY INTEGRATION ENDPOINTS (ASYNC MAIL DISPATCH)
# =========================================================

@app.route('/api/contact', methods=['POST'])
def dispatch_contact_signal():
    """Processes incoming communication package telemetry and pushes notifications to admin inbox."""
    payload = request.get_json()
    
    name = payload.get('name')
    sender_email = payload.get('email')
    user_message = payload.get('message')
    
    try:
        msg = Message(
            subject=f"📡 AuraMarine Alert Signal: Message from {name}",
            recipients=['subiksha1403@gmail.com']
        )
        msg.body = f"""
        AuraMarine Communication Hub Alert Payload:
        -------------------------------------------
        Client Identity Handle: {name}
        Sender Endpoint Route: {sender_email}
        
        Transmission Signal Content:
        "{user_message}"
        -------------------------------------------
        """
        mail.send(msg)
        return jsonify({'status': 'success'}), 200
    except Exception as error:
        print(f"SMTP Server Connection Failure Encountered: {error}")
        return jsonify({'status': 'error', 'message': str(error)}), 500

# =========================================================
# SERVERLESS REGISTRATION EXPOSURE INTERACTION
# =========================================================
# Exposes the main application container target directly for Vercel functions:
app = app

if __name__ == '__main__':
    # Runs exclusively inside local sandbox loops; serverless layers bypass this block entirely
    app.run(debug=True)