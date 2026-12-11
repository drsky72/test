
enter_word = input('Enter a word: ')

def dollarizer(word):
    return word.replace("s", "$")

print (f"Dollarizer: {dollarizer(enter_word)}")

def eurizer(word):
    return word.replace("e", "\u20ac")

print (f"Eurizer: {eurizer(enter_word)}")

result=dollarizer(eurizer(enter_word))
print(f"Replacer:  {result}")

def super_replacer(word):
    step_1 =  dollarizer(enter_word)
    step_2 = eurizer(step_1)
    return step_2
print(f"Super replacer: {super_replacer(enter_word)}")


enter_word = input('Enter a word: ')
def wonky_text(word):
    return word.replace("s", "$").replace("e", "\u20ac").replace("i", "\u00a3")
print(f"Wonky text: {wonky_text(enter_word)}")



enter_the_temperature_in_celsius=float(input("Enter the temperature in Celsius: "))
def celsius_to_fahrenheit(digit):
    result= enter_the_temperature_in_celsius * 9/5 +32
    return result
print(f"Temperature in Farenheit is: {celsius_to_fahrenheit(enter_the_temperature_in_celsius)}")




age= int(input("Please enter your age: "))
def age_in_days(years):
    result=years * 365
    return result
print (f"You are {age_in_days(age)} days old")

principal_amount=float(input("Enter Principal Amount: "))
rate_of_interest=float(input("Enter Rate Of Interest: "))
time_in_years=float(input("Enter Time In Years: "))
def simple_interest(digit):
    result=principal_amount * rate_of_interest * time_in_years
    return result
print(f"Simple Intrest is: {simple_interest(principal_amount)}")

principal_amount = float(input("Enter Principal Amount: "))
rate_of_interest = float(input("Enter Rate Of Interest: "))
time_in_years = float(input("Enter Time In Years: "))

def simple_interest(principal, rate, time):
    result = principal * rate * time
    return result

print(f"Simple Interest is: {simple_interest(principal_amount, rate_of_interest, time_in_years)}")


principal_amount = float(input("Enter Principal Amount: "))
rate_of_interest = float(input("Enter Rate Of Interest: "))
time_in_years = float(input("Enter Time In Years: "))
desired_amount=float(input("Enter Desired Amount: "))
def plan_finances(principal, rate, time, desired_amount):
    interest=principal*rate*time
    final_amount= principal + (principal*rate*time)
    return final_amount
print(f"Your final amount is: {plan_finances(principal_amount, rate_of_interest , time_in_years, desired_amount)} \u20ac ")
if plan_finances(principal_amount, rate_of_interest , time_in_years, desired_amount) >= desired_amount:
    print("You have achieved your desired amount")
else:
    print("You have not achieved your desired amount")




