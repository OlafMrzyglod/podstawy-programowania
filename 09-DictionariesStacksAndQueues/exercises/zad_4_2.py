from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import queue

if __name__ == "__main__":
    files_to_print = queue.Queue()
    while True:
        print("1. Add file to print\n2. Print file\n0. Quit")
        menu = input("Select an option: ")
        if menu == "1":
            file_name = input("Enter file name to print: ").strip()
            if file_name:
                files_to_print.put(file_name)
        elif menu == "2":
            if not files_to_print.empty():
                file_name = files_to_print.get()
                print(f"File {file_name} is currently being printed. Please wait!")
            else:
                print("Print queue is empty")
        elif menu == "0":
            break
        else:
            print("Invalid option")
