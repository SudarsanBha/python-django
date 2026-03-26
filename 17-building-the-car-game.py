command = ""
started = False

while True:
        #command.lower() != "quit":
    command = input("> ").lower()
    if command == "start":
        if started:
            print("Car is already started.")
        else:
            started = True
            print("Car started")

    elif command == "stop":
        if not started:
            print("Car is already stopped.")
        else:
            started = False
            print("Car Stopped")

    elif command == "help":
        print("""
start: To start the car
stop: To stop the car.
quit: To stop the car""")
    elif command == "quit":
        break
    else:
        print("Sorry, i dont understand that.")