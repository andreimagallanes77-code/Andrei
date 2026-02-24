"""
Heart Rate Category Checker
Categories: Athlete, Resting, Normal, High

This program classifies your heart rate (bpm) and gives a short recommendation.
"""

def categorize_heart_rate(bpm: int) -> str:
    """
    Categorize heart rate into:
    - Athlete: bpm <= 59
    - Resting: 60 <= bpm <= 69
    - Normal: 70 <= bpm <= 100
    - High: bpm > 100
    """
    if bpm <= 0:
        return "Invalid"
    if bpm <= 59:
        return "Athlete"
    if 60 <= bpm <= 69:
        return "Resting"
    if 70 <= bpm <= 100:
        return "Normal"
    return "High"

def recommendation(category: str) -> str:
    if category == "Athlete":
        return "Likely athletic or low resting rate. Consult a doctor if you feel dizzy or unwell."
    if category == "Resting":
        return "Healthy resting heart rate. Keep monitoring and maintain cardiovascular health."
    if category == "Normal":
        return "Within normal adult range. Maintain a healthy lifestyle."
    if category == "High":
        return "High heart rate detected. Rest, re-check, and consult a healthcare professional if it persists."
    return "Invalid reading. Enter a positive integer for bpm."

def pretty_print_result(name: str, age: str, bpm: int, category: str):
    print("="*40)
    print(f"Heart Rate Check Result for: [name]")
    if age:
        print(f"Age: [age]")
    print(f"Measured heart rate: [bpm] bpm")
    print(f"Category: [category]")
    print("-"*40)
    print(recommendation(category))
    print("="*40)

def main():
    try:
        name = input("*Enter your name: ").strip() or "Unknown"
        age = input("Enter your age (optional): ").strip()
        bpm_raw = input("*Enter measured heart rate (bpm): ").strip()
        bpm = int(bpm_raw)
    except ValueError:
        print("Invalid input. Please enter an integer for heart rate (bpm).")
        return

    category = categorize_heart_rate(bpm)
    pretty_print_result(name, age, bpm, category)

if __name__ == '__main__':
    main()
