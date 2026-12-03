def classify_cbc(hb, wbc, platelets, sex):
    """Return simple educational flags using illustrative adult intervals."""
    messages = []
    hb_low = 13.5 if sex == "Male" else 12.0
    hb_high = 17.5 if sex == "Male" else 15.5

    if hb < hb_low:
        messages.append("Hemoglobin is below the selected illustrative adult interval.")
    elif hb > hb_high:
        messages.append("Hemoglobin is above the selected illustrative adult interval.")
    else:
        messages.append("Hemoglobin is within the selected illustrative adult interval.")

    if wbc < 4.0:
        messages.append("WBC count is below the illustrative adult interval.")
    elif wbc > 11.0:
        messages.append("WBC count is above the illustrative adult interval.")
    else:
        messages.append("WBC count is within the illustrative adult interval.")

    if platelets < 150:
        messages.append("Platelet count is below the illustrative adult interval.")
    elif platelets > 400:
        messages.append("Platelet count is above the illustrative adult interval.")
    else:
        messages.append("Platelet count is within the illustrative adult interval.")
    return messages


def calculate_indices(hb, rbc, hct):
    """Calculate standard RBC indices from Hb g/dL, RBC million/uL and Hct percent."""
    if rbc <= 0 or hct <= 0:
        raise ValueError("RBC count and hematocrit must be greater than zero.")
    return {
        "MCV": (hct * 10) / rbc,
        "MCH": (hb * 10) / rbc,
        "MCHC": (hb * 100) / hct,
    }


def score_quiz(answers, questions):
    score = 0
    details = []
    for index, question in enumerate(questions):
        selected = answers.get(index)
        correct = selected == question["answer"]
        score += int(correct)
        details.append({
            "number": index + 1,
            "correct": correct,
            "answer": question["answer"],
            "explanation": question["explanation"],
        })
    return score, details
