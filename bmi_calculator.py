def calculate_bmi(weight, height):
    """Calculate BMI using weight (kg) and height (m)."""
    return weight / (height ** 2)

def get_bmi_category(bmi):
    """Return BMI category based on BMI value."""
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25:
        return "Normal"
    elif 25 <= bmi < 30:
        return "Overweight"
    else:
        return "Obese"

def get_valid_float(prompt, min_val, max_val):
    """Get valid float input within specified range."""
    while True:
        try:
            value = float(input(prompt))
            if min_val <= value <= max_val:
                return value
            else:
                print(f"Please enter a value between {min_val} and {max_val}.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def main():
    print("Welcome to the BMI Calculator!")
    
    # Get weight with validation (1 to 300 kg)
    weight = get_valid_float("Enter your weight in kilograms: ", 1, 300)
    
    # Get height with validation (0.5 to 2.5 meters)
    height = get_valid_float("Enter your height in meters: ", 0.5, 2.5)
    
    bmi = calculate_bmi(weight, height)
    category = get_bmi_category(bmi)
    
    print(f"\nYour BMI is: {bmi:.2f}")
    print(f"Category: {category}")
    print(f"Your weight is: {weight} kg")
    print(f"Your height is: {height} m")

if __name__ == "__main__":
    main()