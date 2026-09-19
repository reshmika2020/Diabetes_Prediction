from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

import pickle
import numpy as np
import json
import os


# ==================================================
# FLASK APPLICATION
# ==================================================

app = Flask(__name__)

app.secret_key = "diabetes_prediction_secret_key"


# ==================================================
# FILE PATHS
# ==================================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

MODEL_PATH = os.path.join(
    BASE_DIR,
    "model.pkl"
)

SCALER_PATH = os.path.join(
    BASE_DIR,
    "scaler.pkl"
)

USERS_FILE = os.path.join(
    BASE_DIR,
    "users.json"
)


# ==================================================
# CREATE USERS FILE
# ==================================================

if not os.path.exists(USERS_FILE):

    with open(
        USERS_FILE,
        "w"
    ) as file:

        json.dump([], file)


# ==================================================
# LOAD MACHINE LEARNING MODEL
# ==================================================

with open(
    MODEL_PATH,
    "rb"
) as file:

    model = pickle.load(file)


# ==================================================
# LOAD SCALER
# ==================================================

with open(
    SCALER_PATH,
    "rb"
) as file:

    scaler = pickle.load(file)


# ==================================================
# USER FUNCTIONS
# ==================================================

def load_users():

    with open(
        USERS_FILE,
        "r"
    ) as file:

        return json.load(file)


def save_users(users):

    with open(
        USERS_FILE,
        "w"
    ) as file:

        json.dump(
            users,
            file,
            indent=4
        )


# ==================================================
# HOME
# ==================================================

@app.route("/")
def home():

    if "user" in session:

        return redirect(
            url_for("dashboard")
        )

    return redirect(
        url_for("login")
    )


# ==================================================
# REGISTER
# ==================================================

@app.route(
    "/register",
    methods=["GET", "POST"]
)
def register():

    if request.method == "POST":

        username = request.form[
            "username"
        ]

        email = request.form[
            "email"
        ]

        password = request.form[
            "password"
        ]


        users = load_users()


        # Check existing email

        for user in users:

            if user["email"] == email:

                flash(
                    "Email already registered."
                )

                return redirect(
                    url_for("register")
                )


        # Hash password

        hashed_password = (
            generate_password_hash(
                password
            )
        )


        # Create user

        new_user = {

            "username": username,

            "email": email,

            "password": hashed_password

        }


        users.append(
            new_user
        )


        save_users(
            users
        )


        flash(
            "Registration successful. Please login."
        )


        return redirect(
            url_for("login")
        )


    return render_template(
        "register.html"
    )


# ==================================================
# LOGIN
# ==================================================

@app.route(
    "/login",
    methods=["GET", "POST"]
)
def login():

    if request.method == "POST":

        email = request.form[
            "email"
        ]

        password = request.form[
            "password"
        ]


        users = load_users()


        for user in users:

            if user["email"] == email:

                if check_password_hash(
                    user["password"],
                    password
                ):

                    session["user"] = (
                        user["username"]
                    )

                    session["email"] = (
                        user["email"]
                    )


                    return redirect(
                        url_for("dashboard")
                    )


        flash(
            "Invalid email or password."
        )


        return redirect(
            url_for("login")
        )


    return render_template(
        "login.html"
    )


# ==================================================
# LOGOUT
# ==================================================

@app.route("/logout")
def logout():

    session.clear()

    return redirect(
        url_for("login")
    )


# ==================================================
# DASHBOARD
# ==================================================

@app.route("/dashboard")
def dashboard():

    if "user" not in session:

        return redirect(
            url_for("login")
        )


    return render_template(
        "dashboard.html",
        username=session["user"]
    )


# ==================================================
# DIABETES PREDICTION
# ==================================================

@app.route(
    "/predict",
    methods=["GET", "POST"]
)
def predict():

    if "user" not in session:

        return redirect(
            url_for("login")
        )


    prediction = None

    probability = None


    if request.method == "POST":

        try:

            # -----------------------------------------
            # Get form values
            # -----------------------------------------

            pregnancies = float(
                request.form[
                    "pregnancies"
                ]
            )


            glucose = float(
                request.form[
                    "glucose"
                ]
            )


            blood_pressure = float(
                request.form[
                    "blood_pressure"
                ]
            )


            skin_thickness = float(
                request.form[
                    "skin_thickness"
                ]
            )


            insulin = float(
                request.form[
                    "insulin"
                ]
            )


            bmi = float(
                request.form[
                    "bmi"
                ]
            )


            diabetes_pedigree = float(
                request.form[
                    "diabetes_pedigree"
                ]
            )


            age = float(
                request.form[
                    "age"
                ]
            )


            # -----------------------------------------
            # Create input array
            # -----------------------------------------

            input_data = np.array([[
                pregnancies,
                glucose,
                blood_pressure,
                skin_thickness,
                insulin,
                bmi,
                diabetes_pedigree,
                age
            ]])


            # -----------------------------------------
            # Scale input
            # -----------------------------------------

            input_scaled = scaler.transform(
                input_data
            )


            # -----------------------------------------
            # Predict
            # -----------------------------------------

            result = model.predict(
                input_scaled
            )[0]


            # -----------------------------------------
            # Probability
            # -----------------------------------------

            probability = round(
                model.predict_proba(
                    input_scaled
                )[0][1] * 100,
                2
            )


            # -----------------------------------------
            # Result
            # -----------------------------------------

            if result == 1:

                prediction = (
                    "Diabetes Detected"
                )

            else:

                prediction = (
                    "No Diabetes Detected"
                )


        except Exception as error:

            print(
                "Prediction Error:",
                error
            )

            flash(
                "Please enter valid values."
            )


    return render_template(
        "prediction.html",
        prediction=prediction,
        probability=probability
    )


# ==================================================
# RUN APPLICATION
# ==================================================

if __name__ == "__main__":

    app.run(
        debug=True
    )
