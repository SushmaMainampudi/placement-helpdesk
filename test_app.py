from app import app

def post(**body):
    return app.test_client().post("/check-eligibility", json=body)

def test_eligible():
    r = post(company="company_a", cgpa=8.2, branch="iot", batch=2027)
    assert r.get_json() == {"eligible": True, "reasons": []}

def test_not_eligible():
    r = post(company="company_b", cgpa=7.5, branch="iot", batch=2027)
    assert r.get_json()["eligible"] is False
    assert len(r.get_json()["reasons"]) == 2

def test_bad_input():
    assert post(company="unknown").status_code == 400
