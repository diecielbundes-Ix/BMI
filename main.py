from flask import Flask, render_template, request, redirect, url_for, session
import secrets
import os

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", secrets.token_hex(16))

@app.after_request
def add_header(response):
    response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'
    return response

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/step1', methods=['GET', 'POST'])
def step1():
    if request.method == 'POST':
        session['name'] = request.form.get('name')
        return redirect(url_for('step2'))
    return render_template('step1.html')

@app.route('/step2', methods=['GET', 'POST'])
def step2():
    if 'name' not in session:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        try:
            session['weight'] = float(request.form.get('weight'))
            session['height'] = float(request.form.get('height'))

            weight = session['weight']
            height = session['height']

            bmi = weight / (height ** 2)
            bmi = round(bmi, 1)

            if bmi < 18.5:
                category = "Underweight"
                category_color = "#fdc500"  # Yellow
            elif 18.5 <= bmi < 24.9:
                category = "Normal Weight"
                category_color = "#8cc63f"  # Green
            elif 25 <= bmi < 29.9:
                category = "Overweight"
                category_color = "#ff8c00"  # Orange
            else:
                category = "Obese"
                category_color = "#e74c3c"  # Red

            return render_template(
                'step2.html',
                bmi=bmi,
                category=category,
                category_color=category_color
            )
        except (ValueError, TypeError):
            return render_template('step2.html', error="Please enter valid numbers")
            
    return render_template('step2.html')

@app.route('/clear')
def clear():
    session.clear()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
