from flask import Flask, render_template
from config import get_db_connection

app = Flask(__name__)

# ===========================
# Home route
# ===========================
@app.route('/')
def home():
    return render_template('index.html')

# ===========================
# Donors route
# ===========================
@app.route('/donors')
def donors():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Fetch donor info including total donations
    cursor.execute("""
        SELECT donor_name, blood_group, contact_number, email, status,
               last_donation_date, next_eligible_date, total_donations
        FROM donor_info
        ORDER BY total_donations DESC
    """)
    donors = cursor.fetchall()

    conn.close()
    return render_template('donors.html', donors=donors)
    
@app.route('/emergency')
def emergency():
    return '''
    <html>
        <head>
            <title>🚨 Emergency SOS</title>
            <style>
                body {
                    font-family: 'Segoe UI', sans-serif;
                    background: linear-gradient(135deg, #ff0000, #b30000);
                    color: white;
                    text-align: center;
                    padding-top: 120px;
                }
                h1 {
                    font-size: 48px;
                    margin-bottom: 20px;
                }
                p {
                    font-size: 20px;
                    margin-bottom: 40px;
                }
                a {
                    background: white;
                    color: #b30000;
                    padding: 12px 25px;
                    border-radius: 8px;
                    text-decoration: none;
                    font-weight: bold;
                    transition: 0.3s;
                }
                a:hover {
                    background: #f1f1f1;
                }
            </style>
        </head>
        <body>
            <h1>🚨 Emergency SOS Activated!</h1>
            <p>Connecting you to nearby blood banks and active donors...</p>
            <a href="/">⬅ Back to Home</a>
        </body>
    </html>
    '''
# ===========================
# Patients route
# ===========================
@app.route('/patients')
def patients():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM patient_info")
    patients = cursor.fetchall()
    conn.close()
    return render_template('patients.html', patients=patients)

# ===========================
# Donations route
# ===========================
@app.route('/donations')
def donations():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT d.donor_name, p.patient_name, b.bank_name, dr.donation_date, dr.units_collected
        FROM donation_record dr
        JOIN donor_info d ON dr.donor_id = d.donor_id
        JOIN patient_info p ON dr.patient_id = p.patient_id
        JOIN bloodbank b ON dr.bank_id = b.bank_id
    """)
    donations = cursor.fetchall()
    conn.close()
    return render_template('donations.html', donations=donations)
# ===========================
# Donation Summary route
# ===========================
@app.route('/donation_summary')
def donation_summary():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Fetch donor name, next eligible date, and total lives saved (assuming 1 donation = 1 life)
    cursor.execute("""
        SELECT donor_name, blood_group, next_eligible_date, total_donations
        FROM donor_info
        ORDER BY next_eligible_date ASC
    """)
    donors = cursor.fetchall()

    # Calculate lives saved messages
    for donor in donors:
        lives = donor['total_donations']
        donor['message'] = f"Your donations have saved {lives} precious lives ❤️"

    conn.close()
    return render_template('donation_summary.html', donors=donors)
# ===========================
# Run Flask
# ===========================
if __name__ == '__main__':
    app.run(debug=True)
