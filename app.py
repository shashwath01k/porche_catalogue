from flask import Flask, render_template, request, redirect, url_for
import json
import os
from datetime import datetime

app = Flask(__name__)

cars = [
    {
        "id": 1,
        "name": "Porsche 911 Carrera",
        "year": "2024",
        "price": "₹ 2,50,00,000",
        "image": "p1.png",
        "description": "Classic rear-engine sports car with amazing handling and a timeless design.",
        "specs": {
            "engine": "3.0L twin-turbo flat-six",
            "power": "385 bhp",
            "top_speed": "293 km/h",
            "acceleration": "0-100 km/h in 4.2s",
            "transmission": "8-speed PDK"
        }
    },
    {
        "id": 2,
        "name": "Porsche Taycan",
        "year": "2024",
        "price": "₹ 2,10,00,000",
        "image": "p2.jpg",
        "description": "All-electric performance sedan with instant torque and modern tech.",
        "specs": {
            "engine": "Dual electric motors",
            "power": "430 bhp",
            "top_speed": "260 km/h",
            "acceleration": "0-100 km/h in 4.0s",
            "transmission": "Single-speed"
        }
    },
    {
        "id": 3,
        "name": "Porsche Cayenne",
        "year": "2024",
        "price": "₹ 1,60,00,000",
        "image": "p3.jpg",
        "description": "Luxury SUV that balances comfort, space and real Porsche driving feel.",
        "specs": {
            "engine": "2.9L twin-turbo V6",
            "power": "340 bhp",
            "top_speed": "245 km/h",
            "acceleration": "0-100 km/h in 5.9s",
            "transmission": "8-speed automatic"
        }
    }
]

ENQUIRIES_FILE = "enquiries.json"

def load_enquiries():
    if not os.path.exists(ENQUIRIES_FILE):
        return []
    try:
        with open(ENQUIRIES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []

def save_enquiry(entry):
    entries = load_enquiries()
    entries.append(entry)
    with open(ENQUIRIES_FILE, "w", encoding="utf-8") as f:
        json.dump(entries, f, ensure_ascii=False, indent=2)

@app.route('/')
def home():
    return render_template('index.html', cars=cars)

@app.route('/car/<int:car_id>')
def car_detail(car_id):
    car = next((c for c in cars if c["id"] == car_id), None)
    print("DEBUG car_detail ->", {"car_id": car_id, "found": bool(car)})
    return render_template('car.html', car=car)

@app.route('/car/<int:car_id>/specs')
def car_specs(car_id):
    car = next((c for c in cars if c["id"] == car_id), None)
    print("DEBUG car_specs ->", {"car_id": car_id, "found": bool(car)})
    return render_template('specs.html', car=car)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    sent = False
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        message = request.form.get('message', '').strip()
        timestamp = datetime.utcnow().isoformat() + "Z"
        entry = {"name": name, "email": email, "message": message, "time": timestamp}
        try:
            save_enquiry(entry)
            sent = True
            print("DEBUG contact saved ->", entry)
        except Exception as e:
            print("DEBUG contact error ->", str(e))
    else:
        print("DEBUG contact GET")
    return render_template('contact.html', sent=sent)

@app.route('/enquiries')
def enquiries_list():
    entries = load_enquiries()
    return render_template('enquiries.html', entries=entries)

if __name__ == '__main__':
    app.run(debug=True)
