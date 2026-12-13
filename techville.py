def move_forward():
    print(f"Moving forward")

def turn(direction):
    print(f"Turn {direction}")

def start_engine():
    print("starting engine")

def stop_engine():
    print("Stopping engine")    

def follow_roundabout(exit_number):
    print(f"Taking exit number {exit_number} from the roundabout")

def roundabout():
    print("Enter the roundabout")

def techville_city_center( destination, follow_roundabout):
        if destination=="library":
            start_engine()
            move_forward()
            turn("left")
            print("You arrived at the Library!")
            stop_engine()
        elif destination=="tech park":
            start_engine()
            move_forward()   
            turn("right")
            print("You arrived at the Tech park!")
            stop_engine()
        elif destination=="hospital":
            start_engine()
            move_forward()
            roundabout()
            follow_roundabout(1)
            print("You have arrived at Hospital!")
            stop_engine()
        elif destination=="mall":
            start_engine()
            move_forward()
            roundabout()
            follow_roundabout(2)
            move_forward()
            turn("right")
            print("You have arrived at the Mall!")
            stop_engine()
        elif destination=="airport":
            start_engine()
            move_forward()
            roundabout()
            follow_roundabout(3)
            print("You have arrived at the Airport!")
            stop_engine()
        elif destination=="university" or destination=="stadium":
            start_engine()
            move_forward()
            roundabout()
            follow_roundabout(4)
            move_forward()
            if destination=="university":
                turn("left")
                print("You have arrived at University!")
                stop_engine()
            elif destination== "stadium":
                turn("right")
                print("You have arrived at Stadium!") 
                stop_engine() 
        else:
            print("Invalid destination")    
           

destination=input("Where do you want to go? ")


techville_city_center(destination, follow_roundabout)











