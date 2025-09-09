def book_seat(seat_number, booked_seats, total_seats):
    """Books a seat if it is valid and available."""
    if 0 < seat_number <= total_seats and seat_number not in booked_seats:
        booked_seats.append(seat_number)
    return booked_seats

def cancel_seat(seat_number, booked_seats):
    """Cancels a booking if it exists."""
    if seat_number in booked_seats:
        booked_seats.remove(seat_number)
    return booked_seats


if __name__ == "__main__":

    total_seats = 10
    booked_seats = [2, 5, 7]
    seat_to_book = 3
    
    seat_to_cancel = 5

   
    booked_seats = book_seat(seat_to_book, booked_seats, total_seats)
    
    
    all_seats = range(1, total_seats + 1)
    available_seats = [seat for seat in all_seats if seat not in booked_seats]
    
   
    print(f"Available seats: {available_seats}")
