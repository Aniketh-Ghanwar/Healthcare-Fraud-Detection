from flask import Flask, render_template, request, redirect, url_for, session
import pandas as pd
import os
import pickle
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = 'supersecretkey'  # Used for session management

# Load the trained model
with open(r'models\fraud_detection_model.pkl', 'rb') as f:
    model = pickle.load(f)

# Ensure the Excel file for user registration exists
if not os.path.exists('database/users.xlsx'):
    pd.DataFrame(columns=['Username', 'Password']).to_excel('database/users.xlsx', index=False)

# Home page route
@app.route('/')
def home():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('index.html')

# Register route
from werkzeug.security import generate_password_hash

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        try:
            username = request.form['username'].strip()
            password = request.form['password'].strip()
            confirm_password = request.form['confirm_password'].strip()

            # Check if passwords match
            if password != confirm_password:
                return "Passwords do not match!"

            # Check if username already exists
            try:
                users = pd.read_excel('database/users.xlsx')
            except FileNotFoundError:
                users = pd.DataFrame(columns=['Username', 'Password'])

            if username in users['Username'].values:
                return "User already exists. Please login."

            # Hash password using PBKDF2 method (default)
            hashed_password = generate_password_hash(password)

            # Add new user to dataframe
            new_user = pd.DataFrame({'Username': [username], 'Password': [hashed_password]})
            users = pd.concat([users, new_user], ignore_index=True)

            # Save to Excel file
            with pd.ExcelWriter('database/users.xlsx', engine='openpyxl', mode='w') as writer:
                users.to_excel(writer, index=False)

            return "Registration successful!"

        except Exception as e:
            return f"An error occurred: {e}"

    return render_template('register.html')


# Login route
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password'].strip()

        # Read the user data from Excel
        users = pd.read_excel('database/users.xlsx')

        # Check if user exists
        if username in users['Username'].values:
            saved_password = users.loc[users['Username'] == username, 'Password'].values[0]

            # Validate the entered password with the stored hashed password
            if check_password_hash(saved_password, password):
                session['username'] = username
                return redirect(url_for('input_page'))
            else:
                return "Incorrect password. Please try again."
        else:
            return "User does not exist. Please register first."

    return render_template('login.html')

# Input form page
@app.route('/input', methods=['GET', 'POST'])
def input_page():
    if 'username' not in session:
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        input_columns = [
            'RenalDiseaseIndicator', 'ChronicCond_Alzheimer', 'ChronicCond_Heartfailure', 
            'ChronicCond_KidneyDisease', 'ChronicCond_Cancer', 'ChronicCond_ObstrPulmonary', 
            'ChronicCond_Depression', 'ChronicCond_Diabetes', 'ChronicCond_IschemicHeart', 
            'ChronicCond_Osteoporasis', 'ChronicCond_rheumatoidarthritis', 'ChronicCond_stroke', 
            'IPAnnualDeductibleAmt', 'OPAnnualDeductibleAmt'
        ]

        user_input = {col: float(request.form[col]) for col in input_columns}
        session['user_input'] = user_input
        return redirect(url_for('result'))
    
    return render_template('predict.html')

# Result page
@app.route('/result')
def result():
    if 'username' not in session:
        return redirect(url_for('login'))

    user_input = session.get('user_input', {})

    input_columns = [
        'RenalDiseaseIndicator', 'ChronicCond_Alzheimer', 'ChronicCond_Heartfailure', 
        'ChronicCond_KidneyDisease', 'ChronicCond_Cancer', 'ChronicCond_ObstrPulmonary', 
        'ChronicCond_Depression', 'ChronicCond_Diabetes', 'ChronicCond_IschemicHeart', 
        'ChronicCond_Osteoporasis', 'ChronicCond_rheumatoidarthritis', 'ChronicCond_stroke', 
        'IPAnnualDeductibleAmt', 'OPAnnualDeductibleAmt'
    ]

    input_df = pd.DataFrame([user_input])
    input_df = input_df[input_columns]

    # Prediction
    prediction = model.predict(input_df)[0]
    result = "Fraud" if prediction == 1 else "No Fraud"

    return render_template('result.html', result=result)

# Chart page with dummy data
@app.route('/chart')
def chart():
    accuracy = 0.9853
    confusion_matrix = [[1440, 0], [42, 1375]]
    return render_template('dashboard.html', accuracy=accuracy, confusion_matrix=confusion_matrix)

if __name__ == '__main__':
    app.run(debug=True)
