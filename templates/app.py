from flask import Flask, render_template, request, redirect, url_for, session
import random

app = Flask(__name__)
app.secret_key = "supersecretkey"

# Temporary database (list)
users_db = []

# Home route
@app.route('/')
def home():
    return redirect(url_for('login'))

    # Registration
    @app.route('/register', methods=['GET', 'POST'])
    def register():
        if request.method == 'POST':
                username = request.form['username']
                        password = request.form['password']

                                # Check if user exists
                                        for user in users_db:
                                                    if user['username'] == username:
                                                                    return "User already exists!"

                                                                            users_db.append({
                                                                                        'username': username,
                                                                                                    'password': password
                                                                                                            })

                                                                                                                    return redirect(url_for('login'))

                                                                                                                        return render_template('register.html')

                                                                                                                        # Login
                                                                                                                        @app.route('/login', methods=['GET', 'POST'])
                                                                                                                        def login():
                                                                                                                            if request.method == 'POST':
                                                                                                                                    username = request.form['username']
                                                                                                                                            password = request.form['password']

                                                                                                                                                    for user in users_db:
                                                                                                                                                                if user['username'] == username and user['password'] == password:
                                                                                                                                                                                otp = random.randint(100000, 999999)
                                                                                                                                                                                                session['otp'] = str(otp)
                                                                                                                                                                                                                session['temp_user'] = username
                                                                                                                                                                                                                                return render_template('otp.html', otp=otp)

                                                                                                                                                                                                                                        return "Invalid credentials!"

                                                                                                                                                                                                                                            return render_template('login.html')

                                                                                                                                                                                                                                            # OTP Verification
                                                                                                                                                                                                                                            @app.route('/verify_otp', methods=['POST'])
                                                                                                                                                                                                                                            def verify_otp():
                                                                                                                                                                                                                                                entered_otp = request.form['otp']

                                                                                                                                                                                                                                                    if entered_otp == session.get('otp'):
                                                                                                                                                                                                                                                            session['user'] = session.get('temp_user')
                                                                                                                                                                                                                                                                    session.pop('otp', None)
                                                                                                                                                                                                                                                                            session.pop('temp_user', None)
                                                                                                                                                                                                                                                                                    return redirect(url_for('dashboard'))

                                                                                                                                                                                                                                                                                        return "Invalid OTP!"

                                                                                                                                                                                                                                                                                        # Dashboard
                                                                                                                                                                                                                                                                                        @app.route('/dashboard')
                                                                                                                                                                                                                                                                                        def dashboard():
                                                                                                                                                                                                                                                                                            if 'user' in session:
                                                                                                                                                                                                                                                                                                    return render_template('dashboard.html', username=session['user'])
                                                                                                                                                                                                                                                                                                        return redirect(url_for('login'))

                                                                                                                                                                                                                                                                                                        # Logout
                                                                                                                                                                                                                                                                                                        @app.route('/logout')
                                                                                                                                                                                                                                                                                                        def logout():
                                                                                                                                                                                                                                                                                                            session.clear()
                                                                                                                                                                                                                                                                                                                return redirect(url_for('login'))

                                                                                                                                                                                                                                                                                                                if __name__ == '__main__':
                                                                                                                                                                                                                                                                                                                    app.run(debug=True)