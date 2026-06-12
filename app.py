from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
from flask_mysqldb import MySQL
from flask_mail import Mail, Message
from twilio.rest import Client
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

# =========================================================
# 1. UNIFIED EMAIL CONFIGURATION PARAMETERS (Gmail SMTP)
# =========================================================
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True

# CRITICAL: This MUST be the exact email where you generated the 16-character password!
app.config['MAIL_USERNAME'] = 'subiksha1403@gmail.com'  
app.config['MAIL_PASSWORD'] = 'knok rthk dalb hfpb' # <-- PASTE YOUR 16-LETTER APPPASSWORD HERE
app.config['MAIL_DEFAULT_SENDER'] = 'subiksha1403@gmail.com'

mail = Mail(app)

# =========================================================
# 2. TWILIO SMS INITIALIZATION PARAMETERS
# =========================================================
TWILIO_ACCOUNT_SID = 'your_twilio_account_sid_here'   
TWILIO_AUTH_TOKEN = 'your_twilio_auth_token_here'     
TWILIO_PHONE_NUMBER = 'your_twilio_phone_number_here' 

mysql = MySQL(app)

def get_db_cursor():
    return mysql.connection.cursor()

@app.route('/')
def index():
    cursor = get_db_cursor()
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()
    cursor.close()
    return render_template('index.html', products=products)

# =========================================================
# SECURE CONTACT ROUTING ENDPOINT (CORRECTED SYNTAX)
# =========================================================
@app.route('/api/contact', methods=['POST'])
def handle_contact_signal():
    try:
        data = request.get_json()
        name = data.get('name')
        sender_email = data.get('email')
        message_body = data.get('message')
        
        # Correct Python syntax using literal 'not' words
        if not name or not sender_email or not message_body:
            return jsonify({"status": "error", "message": "Missing required fields"}), 400

        # A. Execute Real Email Transmission Loop
        msg = Message(
            subject=f"🚨 New AuraMarine Signal from {name}",
            recipients=['subiksha1403@gmail.com'] # Sends directly to your primary email
        )
        msg.body = f"Sender Name: {name}\nSender Email: {sender_email}\n\nTransmission Body:\n{message_body}"
        
        # Runs the transmission engine
        mail.send(msg) 

        # B. Execute Real Twilio SMS Delivery Loop
        # Remove the '#' symbols below ONLY after pasting your true Twilio SID/Tokens above!
        # client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
        # client.messages.create(
        #     body=f"AuraMarine Alert!\nFrom: {name}\nMsg: {message_body[:50]}",
        #     from_=TWILIO_PHONE_NUMBER,
        #     to='+916374671116'
        # )

        print("DEBUG SUCCESS: Message dispatched successfully!")
        return jsonify({"status": "success", "message": "Signal transmitted successfully."})

    except Exception as e:
        print(f"Transmission Error Exception: {str(e)}")
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/auth', methods=['GET', 'POST'])
def auth():
    if request.method == 'POST':
        action = request.form.get('action')
        cursor = get_db_cursor()
        
        if action == 'signup':
            fullname = request.form.get('fullname')
            email = request.form.get('email')
            password = request.form.get('password')
            
            try:
                cursor.execute(
                    "INSERT INTO users (fullname, email, password, is_verified) VALUES (%s, %s, %s, 0)",
                    (fullname, email, password)
                )
                mysql.connection.commit()
                session['verifying_email'] = email
                flash('Account created! Please verify your account to log in.', 'verify_prompt')
            except Exception as e:
                flash('Email already registered.', 'danger')
            finally:
                cursor.close()
                
        elif action == 'verify':
            email = session.get('verifying_email')
            if email:
                cursor.execute("UPDATE users SET is_verified = 1 WHERE email = %s", (email,))
                mysql.connection.commit()
                cursor.close()
                session.pop('verifying_email',None)
                flash('Verification Successful! You can now log in.', 'success')
                
        elif action == 'login':
            email = request.form.get('email')
            password = request.form.get('password')
            
            cursor.execute("SELECT * FROM users WHERE email = %s AND password = %s", (email, password))
            user = cursor.fetchone()
            cursor.close()
            
            if user:
                if user['is_verified'] == 0:
                    flash('Login Blocked: Please verify your account first.', 'danger')
                else:
                    session['user_id'] = user['id']
                    session['username'] = user['fullname']
                    flash('SUCCESS_LOGIN', 'login_success')
                    return redirect(url_for('index'))
            else:
                flash('Invalid credentials.', 'danger')
                
    return render_template('auth.html')

@app.route('/checkout')
def checkout():
    if 'user_id' not in session:
        return redirect(url_for('auth'))
    return render_template('checkout.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)