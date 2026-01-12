#NAME:Emmanuel Praise Ayomide
#MATRIC NO:BU24CSC1130
#COURSE:COS201
def calculate_tax():
    print("--- 2009 US Federal Income Tax Calculator ---")
    print("Filing Statuses: 0-Single, 1-Married Jointly, 2-Married Separately, 3-Head of Household")

    # 1. Get User Input
    status = int(input("Enter the filing status (0, 1, 2, or 3): "))
    income = float(input("Enter the taxable income: "))

    # 2. Define the Brackets (based on the table provided)
    # Each list represents the upper limit for: 10%, 15%, 25%, 28%, 33%
    brackets = [
        [8350, 33950, 82250, 171550, 372950],  # Single
        [16700, 67900, 137050, 208850, 372950],  # Married Jointly
        [8350, 33950, 68525, 104425, 186475],  # Married Separately
        [11950, 45500, 117450, 190200, 372950]  # Head of Household
    ]

    rates = [0.10, 0.15, 0.25, 0.28, 0.33, 0.35]

    # Select the specific bracket list based on status
    current_bracket = brackets[status]

    # 3. Calculation Loop
    tax = 0
    remaining_income = income
    previous_limit = 0

    for i in range(len(current_bracket)):
        limit = current_bracket[i]
        rate = rates[i]

        if income > limit:
            # Tax the full width of this bracket
            tax += (limit - previous_limit) * rate
            previous_limit = limit
        else:
            # Tax only the remaining income and stop
            tax += (income - previous_limit) * rate
            remaining_income = 0
            break

    # If there is still income above the highest bracket (35% rate)
    if income > current_bracket[-1]:
        tax += (income - current_bracket[-1]) * rates[-1]

    print(f"Tax is ${tax:,.2f}")


calculate_tax()