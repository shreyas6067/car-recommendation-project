from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import mysql.connector
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'
UPLOAD_FOLDER = 'static/cars'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Database connection function
def get_db_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="car_db"
    )
    return conn, conn.cursor(dictionary=True)

# Home page
@app.route('/')
def index():
    return render_template('index.html')


@app.route('/feedback', methods=['GET', 'POST'])
def feedback():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')

        if name and email and message:
            conn, cursor = get_db_connection()
            try:
                sql = "INSERT INTO feedback (name, email, message) VALUES (%s, %s, %s)"
                val = (name, email, message)
                cursor.execute(sql, val)
                conn.commit()
                return "<script>alert('Feedback submitted successfully'); window.location.href='/';</script>"
            except Exception as e:
                return f"<script>alert('Error: {str(e)}'); window.location.href='/feedback';</script>"
            finally:
                cursor.close()
                conn.close()
        else:
            return "<script>alert('All fields are required!'); window.location.href='/feedback';</script>"

    return render_template('index.html')


# User Login
@app.route('/userLogin', methods=['GET', 'POST'])
def userLogin():
    if request.method == 'POST':
        email = request.form['email']
        phone = request.form['phone']

        conn, cursor = get_db_connection()
        cursor.execute("SELECT * FROM users WHERE email = %s AND phone = %s", (email, phone))
        user = cursor.fetchone()
        cursor.close()
        conn.close()

        if user:
            session['user'] = user['name']
            return "<script>alert('Login successful!'); window.location.href='/userDashboard';</script>"
        else:
            return "<script>alert('Invalid email or phone.'); window.location.href='/userLogin';</script>"

    return render_template('userLogin.html')


# User Registration
@app.route('/userRegistration', methods=['GET', 'POST'])
def userRegistration():
    if request.method == 'POST':
        name = request.form['name']
        phone = request.form['phone']
        email = request.form['email']
        address = request.form['address']
        city = request.form['city']

        try:
            conn, cursor = get_db_connection()
            cursor.execute("INSERT INTO users (name, phone, email, address, city) VALUES (%s, %s, %s, %s, %s)",
                           (name, phone, email, address, city))
            conn.commit()
            cursor.close()
            conn.close()
            return "<script>alert('Registration successful! Please log in.'); window.location.href='/userLogin';</script>"
        except Exception as e:
            print("DEBUG ERROR:", str(e))
            return "<script>alert('Email already exists or DB error.'); window.location.href='/userRegistration';</script>"

    return render_template('userRegistration.html')


# User Logout
@app.route('/logout', endpoint='userlogout')
def logout():
    session.pop('user', None)
    return "<script>alert('Logged out successfully.'); window.location.href='/';</script>"


# User Dashboard
@app.route('/userDashboard')
def userDashboard():
    if 'user' not in session:
        return "<script>alert('Please login first!'); window.location.href='/userLogin';</script>"
    return render_template('userDashboard.html', username=session['user'])


@app.route('/get_cars', methods=['GET'])
def get_cars():
    brand = request.args.get('brand', '')
    budget = request.args.get('budget', '')
    fuel = request.args.get('fuel', '')

    conn, cursor = get_db_connection()
    query = "SELECT * FROM cars WHERE 1=1"
    params = []

    if brand:
        query += " AND CarBrand=%s"
        params.append(brand)
    if fuel:
        query += " AND FuelType=%s"
        params.append(fuel)
    if budget:
        if budget == "lt5":
            query += " AND CarPrice < 500000"
        elif budget == "5to10":
            query += " AND CarPrice >= 500000 AND CarPrice <= 1000000"
        elif budget == "10to20":
            query += " AND CarPrice > 1000000 AND CarPrice <= 2000000"
        elif budget == "20to40":
            query += " AND CarPrice > 2000000 AND CarPrice <= 4000000"
        elif budget == "40to60":
            query += " AND CarPrice > 4000000 AND CarPrice <= 6000000"
        elif budget == "60to80":
            query += " AND CarPrice > 6000000 AND CarPrice <= 8000000"
        elif budget == "gt80":
            query += " AND CarPrice > 8000000"

    cursor.execute(query, params)
    cars = cursor.fetchall()

    for car in cars:
        features = []
        if car['Sunroof']: features.append("Sunroof")
        if car['Camera360']: features.append("360° Camera")
        if car['InfotainmentSystem']: features.append("Infotainment System")
        if car['PowerOutlets']: features.append("Power Outlets")
        if car['AutoHold']: features.append("Auto Hold")
        if car['VentilatedSeats']: features.append("Ventilated Seats")
        car['features'] = ', '.join(features)

        # Rename keys for frontend
        car['name'] = car['CarName']
        car['brand'] = car['CarBrand']
        car['fuel_type'] = car['FuelType']
        car['price'] = car['CarPrice']
        car['showroom_address'] = car['ShowroomAddress']
        car['showroom_contact'] = car['ShowroomPhone']
        car['front_image_url'] = url_for('static', filename=car['FrontImage'].split('static/')[-1].replace('\\', '/'))
        car['rear_image_url'] = url_for('static', filename=car['RearImage'].split('static/')[-1].replace('\\', '/'))

    cursor.close()
    conn.close()

    return jsonify(cars)


# Admin Login
@app.route('/adminLogin', methods=['GET', 'POST'])
def adminLogin():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn, cursor = get_db_connection()
        cursor.execute("SELECT * FROM admin WHERE username = %s", (username,))
        admin = cursor.fetchone()
        cursor.close()
        conn.close()

        if admin and admin['password'] == password:
            session['admin'] = admin['username']
            return "<script>alert('Login successful!'); window.location.href='/adminDashboard';</script>"
        else:
            return "<script>alert('Invalid username or password.'); window.location.href='/adminLogin';</script>"

    return render_template('adminLogin.html')


# Admin Dashboard
@app.route('/adminDashboard')
def adminDashboard():
    if 'admin' not in session:
        return "<script>alert('Please login as admin!'); window.location.href='/adminLogin';</script>"

    conn, cursor = get_db_connection()
    cursor.execute("SELECT * FROM cars")
    cars = cursor.fetchall()
    cursor.close()
    conn.close()

    return render_template('adminDashboard.html', username=session['admin'], cars=cars)


# Add a new car
@app.route('/admin/add_car', methods=['POST'])
def add_car():
    car_name = request.form['car_name']
    brand = request.form['car_brand']
    fuel = request.form['fuel_type']
    car_type = request.form['car_type']
    drive = request.form['drive_type']
    price = request.form['price']
    color = request.form['carcolor']
    showroom_name = request.form['showroom_name']
    showroom_phone = request.form['showroom_phone']
    showroom_address = request.form['showroom_address']

    sunroof = 1 if 'sunroof' in request.form else 0
    camera = 1 if 'camera360' in request.form else 0
    infotainment = 1 if 'infotainment' in request.form else 0
    power_outlets = 1 if 'power_outlets' in request.form else 0
    auto_hold = 1 if 'auto_hold' in request.form else 0
    ventilated_seats = 1 if 'ventilated_seats' in request.form else 0

    front_image = request.files['front_image']
    rear_image = request.files['rear_image']

    front_image_path = os.path.join(app.config['UPLOAD_FOLDER'], brand, secure_filename(front_image.filename)).replace('\\', '/')
    rear_image_path = os.path.join(app.config['UPLOAD_FOLDER'], brand, secure_filename(rear_image.filename)).replace('\\', '/')

    os.makedirs(os.path.dirname(front_image_path), exist_ok=True)
    front_image.save(front_image_path)
    rear_image.save(rear_image_path)

    conn, cursor = get_db_connection()
    cursor.execute("""
        INSERT INTO Cars (
            CarName, CarBrand, FuelType, CarType, DriveType, CarPrice,CarColor,
            Sunroof, Camera360, InfotainmentSystem, PowerOutlets, AutoHold, VentilatedSeats, 
            ShowroomName, ShowroomPhone, ShowroomAddress, FrontImage, RearImage
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        car_name, brand, fuel, car_type, drive, price, color,
        sunroof, camera, infotainment, power_outlets, auto_hold, ventilated_seats,
        showroom_name, showroom_phone, showroom_address, front_image_path, rear_image_path
    ))
    conn.commit()
    cursor.close()
    conn.close()

    return "<script>alert('Car added successfully!'); window.location.href='/adminDashboard';</script>"

@app.route('/admin/edit_car/<int:id>', methods=['GET', 'POST'])
def edit_car(id):
    if request.method == 'POST':
        car_name = request.form['car_name']
        car_brand = request.form['car_brand']
        fuel_type = request.form['fuel_type']
        car_type = request.form['car_type']
        drive_type = request.form['drive_type']
        price = request.form['price']
        showroom_name = request.form['showroom_name']
        showroom_phone = request.form['showroom_phone']
        showroom_address = request.form['showroom_address']

        conn, cursor = get_db_connection()
        cursor.execute("SELECT * FROM Cars WHERE id = %s", (id,))
        car = cursor.fetchone()

        # Features
        sunroof = 'sunroof' in request.form if 'sunroof' in request.form else car['Sunroof']
        camera360 = 'camera360' in request.form if 'camera360' in request.form else car['Camera360']
        infotainment = 'infotainment' in request.form if 'infotainment' in request.form else car['InfotainmentSystem']
        power_outlets = 'power_outlets' in request.form if 'power_outlets' in request.form else car['PowerOutlets']
        auto_hold = 'auto_hold' in request.form if 'auto_hold' in request.form else car['AutoHold']
        ventilated_seats = 'ventilated_seats' in request.form if 'ventilated_seats' in request.form else car['VentilatedSeats']

        front_image_path = car['FrontImage']
        rear_image_path = car['RearImage']

        if 'front_image' in request.files:
            front_image = request.files['front_image']
            if front_image.filename:
                front_image_path = os.path.join(app.config['UPLOAD_FOLDER'], car_brand, secure_filename(front_image.filename)).replace('\\', '/')
                os.makedirs(os.path.dirname(front_image_path), exist_ok=True)
                front_image.save(front_image_path)

        if 'rear_image' in request.files:
            rear_image = request.files['rear_image']
            if rear_image.filename:
                rear_image_path = os.path.join(app.config['UPLOAD_FOLDER'], car_brand, secure_filename(rear_image.filename)).replace('\\', '/')
                os.makedirs(os.path.dirname(rear_image_path), exist_ok=True)
                rear_image.save(rear_image_path)

        conn, cursor = get_db_connection()
        update_query = """
        UPDATE Cars SET 
        CarName=%s, 
        CarBrand=%s, 
        FuelType=%s, 
        CarType=%s, 
        DriveType=%s, 
        CarPrice=%s,
        Sunroof=%s, 
        Camera360=%s, 
        InfotainmentSystem=%s, 
        PowerOutlets=%s, 
        AutoHold=%s, 
        VentilatedSeats=%s, 
        ShowroomName=%s, 
        ShowroomPhone=%s, 
        ShowroomAddress=%s,
        FrontImage=%s, 
        RearImage=%s
        WHERE Id=%s
        """
        cursor.execute(update_query, (
            car_name, car_brand, fuel_type, car_type, drive_type, price,
            sunroof, camera360, infotainment, power_outlets,
            auto_hold, ventilated_seats, showroom_name, showroom_phone, showroom_address,
            front_image_path, rear_image_path,
            id
        ))
        conn.commit()
        return "<script>alert('Car details updated successfully.'); window.location.href='/adminDashboard';</script>"

    conn, cursor = get_db_connection()
    cursor.execute("SELECT * FROM Cars WHERE id = %s", (id,))
    car = cursor.fetchone()
    return render_template('edit_car.html', car=car)

@app.route('/admin/delete_car/<int:id>', methods=['GET'])
def delete_car(id):
    conn, cursor = get_db_connection()
    try:
        cursor.execute("DELETE FROM Cars WHERE Id = %s", (id,))
        conn.commit()
        return "<script>alert('Car deleted successfully.'); window.location.href='/adminDashboard';</script>"
    except Exception as e:
        print(f"Error deleting car: {e}")
        return "<script>alert('Error deleting car.'); window.location.href='/adminDashboard';</script>"
    finally:
        cursor.close()
        conn.close()

@app.route('/viewFeedback')
def view_feedback():
    if 'admin' not in session:
        return "<script>alert('Please log in first.'); window.location.href='/adminLogin';</script>"
    conn, cursor = get_db_connection()
    cursor.execute("SELECT * FROM feedback")
    feedback_list = cursor.fetchall()
    return render_template('viewFeedback.html', feedback_list=feedback_list)

@app.route('/viewUserReg')
def view_userreg():
    if 'admin' not in session:
        return "<script>alert('Please log in first.'); window.location.href='/adminLogin';</script>"
    conn, cursor = get_db_connection()
    cursor.execute("SELECT * FROM users")
    user_list = cursor.fetchall()
    return render_template('viewUser.html', user_list=user_list)

if __name__ == '__main__':
    app.run(debug=True)
