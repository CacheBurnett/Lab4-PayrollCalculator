# Employee Payroll Calculator
# Calculates gross pay with or without overtime based on hours worked.

#Will calculate gross pay including overtime using 1.5 rate.
#Will display regular hours, overtime hours, and gross pay with overtime included.

def calcPayWithOvertime(hours, rate):

    regular_hours = 40
    overtime_hours = hours - regular_hours
    overtime_rate = rate * 1.5

    regular_pay = regular_hours * rate
    overtime_pay = overtime_hours * overtime_rate
    total_pay = regular_pay + overtime_pay

    print(f"\nRegular hours: {regular_hours}")
    print(f"Overtime hours: {overtime_hours}")
    print(f"Gross pay (including overtime): ${total_pay:.2f}")

#Will calculate gross pay for 40 hours of less.
#Will display regular hours, overtime hours(auto 0) and gross pay.

def calcRegularPay(hours, rate):
    """Calculate and display gross pay for 40 hours or fewer."""
    gross_pay = hours * rate

    print(f"\nRegular hours: {hours}")
    print("Overtime hours: 0")
    print(f"Gross pay: ${gross_pay:.2f}")

#Will collect input from user
#Will calculate pay

def main():

    hours = float(input("Enter the number of hours worked: "))
    rate = float(input("Enter the hourly pay rate: "))

    if hours > 40:
        calcPayWithOvertime(hours, rate)
    else:
        calcRegularPay(hours, rate)


#Will start the program
main()