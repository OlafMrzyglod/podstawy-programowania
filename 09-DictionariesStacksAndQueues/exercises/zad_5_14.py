from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import queue

if __name__ == "__main__":
    customers = queue.Queue()
    next_ticket = 1
    while True:
        print("1. New customer\n2. Serve next customer\n0. Quit")
        choice = input("Select an option: ")
        if choice == "1":
            customers.put(next_ticket)
            print(f"Your ticket number: {next_ticket}")
            next_ticket += 1
        elif choice == "2":
            if customers.empty():
                print("No customers waiting")
            else:
                print(f"Now serving ticket number: {customers.get()}")
        elif choice == "0":
            break
        else:
            print("Invalid option")
