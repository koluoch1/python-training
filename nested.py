# # eligible to vote
# age = input('enter your age: ')
# age = int(age)

# if age >= 18:
#     register = input('Are you a registered Voter yes/no: ').lower().strip()
#     if register == 'yes':
#         print('Eligible to Vote')
#     else:
#         print('You are not eligible to vote because you are not a registered voter')
# else:
#     print('you are not Eligible to vote because you are not a kenya citizen')

#     # eligible to drive

# age = input('Enter your Age: ')
# age = int(age)

# if age >= 18:
#     license = input('Do you have your license yes/no: ').strip().lower()
#     if license == 'yes':
#         print('Eligible to drive')
#     else:
#         print('Not Eligible to drive no driver`s license')
# else:
#     print('Too young to drive')

# Write a program that:
# => Takes the user's credit score and annual income as input.
# => If the credit score is above 700, check if the income is above 50,000.
# => If both conditions are met, print "Loan approved."
# => If only the credit score is high, print "Income requirement not met."
# => If the credit score is below 700, print "Credit score too low."

credit_score=input('Enter your credit score:')
credit_score=int(credit_score)
annual_income=input('Enter your annual income:')
annual_income=float(annual_income)

if credit_score>700:
    if annual_income>50000:
        print("Loan Approved")
    else:
        print("Income requirement not met")
else:
    print("Credit score too low")