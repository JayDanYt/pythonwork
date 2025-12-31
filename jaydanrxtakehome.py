brackets = [
    [
        (8350, 0.10),
        (33950, 0.15),
        (82250, 0.25),
        (171550, 0.28),
        (372950, 0.33),
        (float('inf'), 0.35)
    ],
    [
        (16700, 0.10),
        (67900, 0.15),
        (137050, 0.25),
        (208850, 0.28),
        (372950, 0.33),
        (float('inf'), 0.35)
    ],
    [
        (8350, 0.10),
        (33950, 0.15),
        (68525, 0.25),
        (104425, 0.28),
        (186475, 0.33),
        (float('inf'), 0.35)
    ],
    [
        (11950, 0.10),
        (45500, 0.15),
        (117450, 0.25),
        (190200, 0.28),
        (372950, 0.33),
        (float('inf'), 0.35)
    ]
]
status_names = [
    "Single",
    "Married Filing Jointly or Qualifying Widow(er)",
    "Married Filing Separately",
    "Head of Household"
]

def compute_tax(status: int, income: float) -> float:
    if status < 0 or status > 3:
        raise ValueError("Invalid filing status")
    if income < 0:
        raise ValueError("Income cannot be negative")
    
    tax = 0.0
    remaining = income
    prev_limit = 0.0
    
    for upper, rate in brackets[status]:
        if remaining <= 0:
            break
        taxable_in_bracket = min(remaining, upper - prev_limit)
        tax += taxable_in_bracket * rate
        remaining -= taxable_in_bracket
        prev_limit = upper
    
    return tax

def main():
    print("2009 U.S. Federal Personal Income Tax Calculator")
    print()
    
    while True:
        try:
            status_input = int(input("Enter filing status (0=Single, 1=Married Jointly, 2=Married Separately, 3=Head of Household): "))
            if status_input in [0, 1, 2, 3]:
                break
            else:
                print("Please enter 0, 1, 2, or 3.")
        except ValueError:
            print("Please enter a valid integer.")
    
    while True:
        try:
            income = float(input("Enter your taxable income: $"))
            if income >= 0:
                break
            else:
                print("Income cannot be negative.")
        except ValueError:
            print("Please enter a valid number.")
    
    tax = compute_tax(status_input, income)
    
    print()
    print(f"Filing Status: {status_names[status_input]}")
    print(f"Taxable Income: ${income:,.2f}")
    print(f"Tax Owed (2009 rates): ${tax:,.2f}")

if __name__ == "__main__":
    main()