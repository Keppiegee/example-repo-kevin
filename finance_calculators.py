import math 
# Start 
# Ask the user to select either, bond or investment to proceed
# IF the input is invalid, display error message
# IF user selects "investment":
#   -Ask for the deposit amount.
#   -Ask for the intertest rate (as a percentage).
#   -Convert the interest rate to a decimal.
#   -Ask if the interest is "simple" or "compound".
#   -IF simple, calculate total = deposit * (1 + rate * years).
#   -IF compound, calculate total = deposit * (1 + rate) ^ years.
#   -Display the total amount
# ELSE IF user selects "bond":
#   -Ask for the value of the house. 
#   -Ask interest rate rate (as a percentage).
#   -Convert the interest rate to a decimal.
#   -Ask for the number of months to repay.
#   -Calculate repayment = (monthly interest * house value) / (1 - (1 + monthly interests) ^ -months).
#   -Display the monthly amount
# End






while True:

    user_input = input("Select either, bond or investment to proceed: ").lower()

    if user_input not in ["investment", "bond"]:
        print("Invalid response, error!")

    elif user_input == "investment":

        deposit = float(input("Enter Amount of deposit: "))
        interest_rate = float(input("Interest rate: ")) / 100
        number_of_years = int(input(f"How many years would you like to invest: "))
   
        interest_type = input("Type of interest, simple or compound: ").lower()

        if  interest_type == "simple":
            total = deposit * (1 + interest_rate * number_of_years)
            print(f"total amount after {number_of_years} with simple interest: {total:.2f}")

        elif interest_type == "compound":
            total = deposit * math.pow(1 + interest_rate, number_of_years)
            print(f"total amount after {number_of_years} years of compounding: {total:.2f}")

        else:
            print("invalid interest type")
    
    elif user_input == "bond":

        house_value = float(input("Value of house: "))
        interest_rate = float(input("Annual interest rate: ")) / 100
        months = int(input("number of months for repayment: "))
        monthly_interests = interest_rate / 12
        repayment = (monthly_interests * house_value) / (1 -(1 + monthly_interests) ** -months)
        print(f"the monthly repayment amount is: {repayment:.2f}")







