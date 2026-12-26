from flask import Flask, request, jsonify

app = Flask(__name__)

# SAMPLE rules: replace with your college's or companies' real criteria
COMPANIES = {
    "company_a": {"min_cgpa": 7.0, "branches": ["CSE", "IT", "ECE", "IOT"], "batch": 2027},
    "company_b": {"min_cgpa": 8.0, "branches": ["CSE", "IT"], "batch": 2027},
}

@app.post("/check-eligibility")
def check_eligibility():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="Send a JSON object"), 400
    try:
        rule = COMPANIES[str(data["company"]).lower()]
        cgpa = float(data["cgpa"])
        branch = str(data["branch"]).upper()
        batch = int(data["batch"])
    except (KeyError, TypeError, ValueError):
        return jsonify(error="Need a known company, numeric cgpa, branch and batch"), 400
    if not 0 <= cgpa <= 10:
        return jsonify(error="cgpa must be between 0 and 10"), 400

    reasons = []
    if cgpa < rule["min_cgpa"]:
        reasons.append(f"Minimum CGPA is {rule['min_cgpa']}")
    if branch not in rule["branches"]:
        reasons.append(f"Branch {branch} is not allowed")
    if batch != rule["batch"]:
        reasons.append(f"Only the {rule['batch']} batch can apply")
    return jsonify(eligible=not reasons, reasons=reasons)

if __name__ == "__main__":
    app.run()
