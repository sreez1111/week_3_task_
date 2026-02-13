# Online Ticket Booking Simulation

total_seats = 50

while total_seats > 0:
    try:
        print("\nAvailable seats:", total_seats)

        tickets = input("Enter number of tickets to book: ")

        # Handle user enters text instead of number
        if not tickets.isdigit():
            raise Exception("Invalid input! Please enter a number.")

        tickets = int(tickets)

        # Handle negative or zero ticket request
        if tickets <= 0:
            raise Exception("Ticket number must be greater than zero.")

        # Handle booking more seats than available
        if tickets > total_seats:
            raise Exception("Not enough seats available.")

        # Reduce seat count after booking
        total_seats -= tickets
        print("Booking successful!")

    except Exception as e:
        print("Error:", e)

print("\nAll seats are booked. Booking closed.")
