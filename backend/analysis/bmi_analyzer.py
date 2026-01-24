# backend/analysis/bmi_analyzer.py
def calculate_bmi(height_cm, weight_kg):
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)

    if bmi < 18.5:
        category = "Underweight"
        advice = "Include more protein-rich foods and whole grains in your diet."
    elif 18.5 <= bmi < 24.9:
        category = "Normal"
        advice = "Great! Maintain your healthy lifestyle with regular exercise."
    elif 25 <= bmi < 29.9:
        category = "Overweight"
        advice = "Try reducing refined carbs and include daily walks in your routine."
    else:
        category = "Obese"
        advice = "Consider consulting a nutritionist and engage in light workouts daily."

    return {
        "bmi": round(bmi, 2),
        "category": category,
        "advice": advice
    }
