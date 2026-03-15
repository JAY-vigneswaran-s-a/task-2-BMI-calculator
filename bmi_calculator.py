def get_valid_input(prompt, input_type=float, min_value=0):
    """
    Get validated user input with error handling.
    
    Args:
        prompt (str): The message to display to the user
        input_type (type): The type to convert the input to (float or int)
        min_value (float): Minimum allowed value (default: 0)
    
    Returns:
        Validated user input
    """
    while True:
        try:
            value = input_type(input(prompt))
            if value <= 0:
                print("Error: Value must be greater than 0. Please try again.")
                continue
            # Additional check for height (should be reasonable human height in meters)
            if "height" in prompt.lower() and (value > 3.0 or value < 0.5):
                print("Error: Height seems incorrect. Please enter height in meters (e.g., 1.75 for 175cm).")
                continue
            return value
        except ValueError:
            print("Error: Please enter a valid number. Try again.")

def calculate_bmi(weight, height):
    """
    Calculate BMI using the formula: BMI = weight / (height * height)
    
    Args:
        weight (float): Weight in kilograms
        height (float): Height in meters
    
    Returns:
        float: Calculated BMI value
    """
    return weight / (height * height)

def categorize_bmi(bmi):
    """
    Categorize BMI value into health categories.
    
    Args:
        bmi (float): BMI value
    
    Returns:
        tuple: (category, description)
    """
    if bmi < 18.5:
        return "Underweight", "BMI below 18.5 indicates underweight status"
    elif 18.5 <= bmi < 25:
        return "Normal", "BMI between 18.5 and 24.9 indicates normal weight"
    elif 25 <= bmi < 30:
        return "Overweight", "BMI between 25 and 29.9 indicates overweight status"
    else:
        return "Obese", "BMI of 30 or higher indicates obesity"

def display_results(bmi, category, description):
    """
    Display the BMI calculation results in a formatted way.
    
    Args:
        bmi (float): Calculated BMI value
        category (str): BMI category
        description (str): Category description
    """
    print("\n" + "="*40)
    print("           BMI CALCULATION RESULTS")
    print("="*40)
    print(f"Your BMI is: {bmi:.2f}")
    print(f"Category: {category}")
    print(f"Description: {description}")
    print("="*40)

def main():
    """
    Main function to run the BMI calculator program.
    """
    print("Welcome to the BMI Calculator!")
    print("This program will calculate your Body Mass Index (BMI)")
    print("and categorize your weight status.\n")
    
    # Get user input with validation
    print("Please enter your measurements:")
    print("Note: Enter height in meters (e.g., 1.87 for 187cm)")
    weight = get_valid_input("Enter your weight in kilograms (kg): ", float)
    height = get_valid_input("Enter your height in meters (m): ", float)
    
    # Debug prints to check values
    print(f"\nDebug - Weight: {weight}, Height: {height}")
    
    # Calculate BMI
    bmi = calculate_bmi(weight, height)
    
    # Debug print for BMI
    print(f"Debug - Calculated BMI: {bmi}")
    
    # Categorize BMI
    category, description = categorize_bmi(bmi)
    
    # Display results
    display_results(bmi, category, description)

# Run the program
if __name__ == "__main__":
    main()
