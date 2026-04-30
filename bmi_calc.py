def calculate_bmi(weight_kg, height_cm):
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)
    return round(bmi, 2)

def get_bmi_category(bmi):
    if bmi < 18.5:
        return "Ondergewicht"
    elif bmi < 25:
        return "Normaal gewicht"
    elif bmi < 30:
        return "Overgewicht"
    else:
        return "Obesitas"

def calculate_calories(weight_kg, height_cm, age, gender, activity):
    # Harris-Benedict formule
    if gender == "man":
        bmr = 88.36 + (13.4 * weight_kg) + (4.8 * height_cm) - (5.7 * age)
    else:
        bmr = 447.6 + (9.2 * weight_kg) + (3.1 * height_cm) - (4.3 * age)

    activity_factors = {
        "weinig":     1.2,
        "licht":      1.375,
        "matig":      1.55,
        "actief":     1.725,
        "zeer actief": 1.9
    }

    factor = activity_factors.get(activity, 1.2)
    calories = bmr * factor
    return round(calories)

# ---- TEST ----
weight = 70
height = 175
age = 22
gender = "man"
activity = "matig"

bmi = calculate_bmi(weight, height)
category = get_bmi_category(bmi)
calories = calculate_calories(weight, height, age, gender, activity)

print(f"BMI: {bmi}")
print(f"Categorie: {category}")
print(f"Dagelijkse caloriebehoefte: {calories} kcal")