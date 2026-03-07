from flask import Flask, render_template, request
import joblib
import numpy as np

# ==========================
# LOAD TRAINED MODEL
# ==========================
model = joblib.load('../Insurance/insurance_charge_dtr_joblib')

app = Flask(__name__)

# ==========================
# SAFE FUNCTIONS
# ==========================

def get_int(value, default=0):
    try:
        return int(value)
    except:
        return default

def get_float(value, default=0.0):
    try:
        return float(value)
    except:
        return default


# ==========================
# HOME PAGE
# ==========================

@app.route('/')
def home():
    return render_template("index.html")


# ==========================
# ABOUT PAGE
# ==========================

@app.route('/about')
def about():
    return render_template("about.html")


# ==========================
# CONTACT PAGE
# ==========================

@app.route('/contact')
def contact():
    return render_template("contact.html")


# ==========================
# PROJECT PAGE
# ==========================

@app.route('/project')
@app.route('/project.html')   # extra route added
def project():
    return render_template("project.html")


# ==========================
# PREDICT FUNCTION
# ==========================

@app.route('/predict', methods=['GET','POST'])
def predict():

    if request.method == 'POST':

        try:

            age = get_int(request.form.get('age'))
            sex = get_int(request.form.get('sex'))
            bmi = get_float(request.form.get('bmi'))
            children = get_int(request.form.get('children'))
            smoker = get_int(request.form.get('smoker'))
            region = get_int(request.form.get('region'))

            data = np.array([[age, sex, bmi, children, smoker, region]])

            prediction = model.predict(data)[0]

            result = f"Estimated Annual Premium: ₹ {round(prediction,2)}"

            return render_template("project.html", prediction=result)

        except Exception as e:
            return render_template("project.html", prediction=f"Error : {str(e)}")

    return render_template("project.html")


# ==========================
# RUN APP
# ==========================

if __name__ == "__main__":
    app.run(debug=True)