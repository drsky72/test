turkey_cooking_time=14
ham_cooking_time=5
start_time=float(input("Cooking start time is: "))


def cooking_end_time(start_time, duration):
    end_time=(start_time + duration)%24
    return end_time
   


# print(cooking_end_time(13,8))
print(f"Take the turkey out the oven at {cooking_end_time(start_time,turkey_cooking_time)} o'clock")
print(f"Take the ham out the oven at {cooking_end_time(start_time,ham_cooking_time)} o'clock")