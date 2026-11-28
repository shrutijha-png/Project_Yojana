from flask import Flask, render_template, request
import pandas as pd
from pathlib import Path
import sys

# Connect the main project folder
project_folder = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(project_folder))

# Import recommendation function
from models.recommender import recommend_schemes

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/find-schemes")
def find_schemes():
    return render_template("find.html")


@app.route("/recommend", methods=["POST"])
def recommend():

    # Get details from the form
    age_value = request.form.get("age", "").strip()
    state = request.form.get("state")
    category = request.form.get("category")
    occupation = request.form.get("occupation")
    education = request.form.get("education")
    gender = request.form.get("gender")
    disability = request.form.get("disability")
    rank_value = request.form.get("rank", "").strip()
    income_value = request.form.get("income", "").strip()

    try:
        age = int(age_value)
        rank = int(rank_value) if rank_value else None
        income = float(income_value) if income_value else None

    except ValueError:
        return render_template(
            "find.html",
            error="Please enter valid numeric values. Check your Age, Rank and Income."
        ), 400

    if age < 1 or age > 100:
        return render_template(
            "find.html",
            error="Age must be between 1 and 100."
        ), 400

    if rank is not None and rank < 0:
        return render_template(
            "find.html",
            error="Rank cannot be negative."
        ), 400

    if income is not None and income < 0:
        return render_template(
            "find.html",
            error="Income cannot be negative."
        ), 400

    # Call recommendation function
    results = recommend_schemes(
        age=age,
        state=state,
        category=category,
        occupation=occupation,
        education=education,
        rank=rank,
        income=income,
        gender=gender,
        disability=disability
    )

    return render_template(
        "results.html",
        recommendations=results
    )


@app.route("/explore")
def explore():

    dataset_path = project_folder / "dataset" / "yojana_sathi_final.csv"

    data = pd.read_csv(dataset_path)
    data = data.fillna("")

    category = request.args.get("category", "").strip()

    category_schemes = {

        "Education": [
            "YS011", "YS012", "YS013", "YS014", "YS015", "YS028"
        ],

        "Employment": [
            "YS009", "YS026", "YS027", "YS028", "YS029", "YS030"
        ],

        "Women Welfare": [
            "YS016", "YS017", "YS018", "YS019", "YS020"
        ],

        "Agriculture": [
            "YS001", "YS002", "YS003", "YS004", "YS005"
        ],

        "Housing & Basic Support": [
            "YS006", "YS007", "YS021"
        ],

        "Financial & Social Security": [
            "YS008", "YS010", "YS022", "YS023",
            "YS024", "YS025"
        ]
    }

    if category in category_schemes:

        data = data[
            data["Scheme_ID"].isin(category_schemes[category])
        ]

    print("Selected Category:", category)
    print("Number of Schemes:", len(data))

    schemes = data.to_dict(orient="records")

    return render_template(
        "explore.html",
        schemes=schemes,
        selected_category=category
    )
 
@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)