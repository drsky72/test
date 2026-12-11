def move_forward():
    print("Moving forward")

def turn(direction):
    print(f"Turning  {direction}")

def start_engine():
    print("Starting engine")

def stop_engine():
    print("Stopping engine")



destination=input("Where do you want to go? ")


start_engine()
move_forward()


if destination == "school":
    turn ("right")
    print ("We arrived at school!")
    stop_engine()

elif destination == "grocery store" or destination == "dentist":
        turn ("left")
        move_forward()
        if destination == "grocery store":
             turn ("left")
             print ("We arrived at grocery store!")
            
        else:
             turn ("left")
             print ("We arrived at dentist!")
        
        stop_engine()

elif destination == "restaurant":
        move_forward()
        print ("We arrived at restaurant!")
        stop_engine()



else:
     print("Invalid destination")







