# 11. Übungszettel - Datenvisualisierung
# Rifat Abdur Rob (5569970), Tomy Duong (5574757), Lennard Scholz (5595162), Hristo Popovski (5576331)

from flask import Flask, jsonify, request
import pandas as pd

app = Flask(__name__)

# Load CSVs
try:
    gini = pd.read_csv("Income distribution database.csv", low_memory=False)
    enrollment = pd.read_csv("Number of enrolled adults by age and level of education.csv", low_memory=False)
    income_growth = pd.read_csv("NAAG Chapter 2 Income.csv", low_memory=False)
    migration = pd.read_csv("International migration database.csv", low_memory=False)
except Exception as e:
    print("Error loading one or more CSV files:", e)
    gini = pd.DataFrame()
    enrollment = pd.DataFrame()
    income_growth = pd.DataFrame()
    migration = pd.DataFrame()

# Basic type cleaning
for df in [gini, enrollment, income_growth, migration]:
    if 'TIME_PERIOD' in df.columns:
        df['TIME_PERIOD'] = pd.to_numeric(df['TIME_PERIOD'], errors='coerce')
    if 'OBS_VALUE' in df.columns:
        df['OBS_VALUE'] = pd.to_numeric(df['OBS_VALUE'], errors='coerce')

def filter_df(df, country=None, year=None):
    if df.empty:
        return pd.DataFrame()
    q = df.copy()
    if country:
        q = q[q['REF_AREA'].str.upper() == country.upper()]
    if year is not None:
        q = q[q['TIME_PERIOD'] == year]
    return q.dropna(subset=['OBS_VALUE'])  # remove rows without real values


@app.route("/gini", methods=["GET"])
def get_gini():
    country = request.args.get("country")
    year_str = request.args.get("year")
    year = int(year_str) if year_str and year_str.isdigit() else None
    df = filter_df(gini, country=country, year=year)
    if df.empty:
        return jsonify({"error": "No Gini data found"}), 404
    return jsonify(df.to_dict(orient="records"))


@app.route("/enrollment", methods=["GET"])
def get_enrollment():
    country = request.args.get("country")
    df = filter_df(enrollment, country=country)
    if df.empty:
        return jsonify({"error": "No enrollment data found"}), 404
    return jsonify(df.to_dict(orient="records"))


@app.route("/income_growth", methods=["GET"])
def get_income_growth():
    country = request.args.get("country")
    year_str = request.args.get("year")
    year = int(year_str) if year_str and year_str.isdigit() else None
    df = filter_df(income_growth, country=country, year=year)
    if df.empty:
        return jsonify({"error": "No income growth data found"}), 404
    return jsonify(df.to_dict(orient="records"))


@app.route("/countries", methods=["GET"])
def get_countries():
    countries = set()
    if not gini.empty:
        countries.update(gini['REF_AREA'].dropna().unique())
    if not enrollment.empty:
        countries.update(enrollment['REF_AREA'].dropna().unique())
    if not income_growth.empty:
        countries.update(income_growth['REF_AREA'].dropna().unique())
    if not migration.empty:
        countries.update(migration['REF_AREA'].dropna().unique())
    return jsonify(sorted(list(countries)))


@app.route("/migration", methods=["GET"])
def get_migration():
    country = request.args.get("country")
    year_str = request.args.get("year")
    year = int(year_str) if year_str and year_str.isdigit() else None
    df = filter_df(migration, country=country, year=year)
    if df.empty:
        return jsonify({"error": "No migration data found"}), 404
    return jsonify(df.to_dict(orient="records"))

if __name__ == "__main__":
    print("Starting Flask API on http://127.0.0.1:5000")
    app.run(debug=True, port=5000)