# turkey_cooking_time=14
# ham_cooking_time=5
# turkey_start_time=float(input("Turkey cooking start time is: "))
# ham_start_time=float(input("Ham cooking start time is: "))

# def cooking_end_time(start_time, duration):
#     end_time=(start_time + duration)%24
#     return end_time
   


# # print(cooking_end_time(13,8))
# print(f"Take the turkey out the oven at {cooking_end_time(turkey_start_time,turkey_cooking_time)} o'clock")
# print(f"Take the ham out the oven at {cooking_end_time(ham_start_time,ham_cooking_time)} o'clock")

turkey_cooking_time = 14
ham_cooking_time = 5

def cooking_end_time(start_time, duration):
    end_time = (start_time + duration) % 24
    return end_time

# Ask what the user is cooking and convert to lowercase
choice = input("What are you cooking (turkey, ham, or both)? ").lower()

# Check for turkey (also triggers if user types "both")
if "turkey" in choice or "both" in choice:
    turkey_start_time = float(input("Turkey cooking start time is: "))
    print(f"Take the turkey out the oven at {cooking_end_time(turkey_start_time, turkey_cooking_time)} o'clock")

# Check for ham (also triggers if user types "both")
elif "ham" in choice or "both" in choice:
    ham_start_time = float(input("Ham cooking start time is: "))
    print(f"Take the ham out the oven at {cooking_end_time(ham_start_time, ham_cooking_time)} o'clock")
