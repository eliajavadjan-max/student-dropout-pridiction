def predict_dropout(attendance, marks, study_hours, fee_status):

    score = 0

    if attendance < 60:
        score += 40

    if marks < 40:
        score += 30

    if study_hours < 2:
        score += 20

    if fee_status == "Unpaid":
        score += 10

    if score >= 50:
        result = "High Risk"
    elif score >= 30:
        result = "Medium Risk"
    else:
        result = "Low Risk"

    return result