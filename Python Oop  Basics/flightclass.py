class Flight:
    def __init__(self, flight_number, origin, destination, total_seats):
        self.flight_number = flight_number
        self.origin = origin
        self.destination = destination
        self.total_seats = total_seats
        self.booked_seats = 0

    def book_seat(self):
        if self.booked_seats < self.total_seats:
            self.booked_seats += 1
            return True
        else:
            return False

    def get_available_seats(self):
        return self.total_seats - self.booked_seats

flight = Flight("AA123", "New York", "Los Angeles", 100)
print(f"Available seats: {flight.get_available_seats()}")
flight.book_seat()
print(f"Available seats: {flight.get_available_seats()}")
