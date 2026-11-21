cinema_seats = [['A', 'A', 'B', 'A', 'A'], ['A', 'B', 'B', 'A', 'A'], ['A', 'A', 'A', 'A', 'B'], ['B', 'A', 'A', 'A', 'A'], ['A', 'B', 'A', 'A', 'A']]

def seats_total(seats):
    return sum(len(row) for row in seats)


def seats_available(seats):
    return sum(row.count("A") for row in seats)


def seats_booked(seats):
    return sum(row.count("B") for row in seats)


def seat_status(seats, row, place):
    if not 1 <= row <= len(seats) or not 1 <= place <= len(seats[row - 1]):
        raise ValueError("Invalid seat coordinates")
    return "available" if seats[row - 1][place - 1] == "A" else "booked"

if __name__ == "__main__":
    print("CINEMA INFORMATION TABLE")
    print("Total seats:", seats_total(cinema_seats))
    print("Seats available:", seats_available(cinema_seats))
    print("Seats booked:", seats_booked(cinema_seats))
    for row, place in ((1, 1), (5, 5), (3, 5)):
        print(f"Seat in row {row}, place {place}: {seat_status(cinema_seats, row, place)}")
