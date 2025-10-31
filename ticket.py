import uuid  

class Ticket:
    def __init__(self, ticket_id, source, destination, stations_crossed, price):
        self.ticket_id = ticket_id
        self.source = source
        self.destination = destination
        self.stations_crossed = stations_crossed
        self.price = price

    def __str__(self):
        return (f"Ticket ID: {self.ticket_id}\n"
                f"From: {self.source}\n"
                f"To: {self.destination}\n"
                f"Stations crossed: {self.stations_crossed}\n"
                f"Price: ₹{self.price}")
