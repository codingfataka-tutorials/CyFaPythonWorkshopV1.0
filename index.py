from  CourseManager import *
from helpers.index_helper import *
import time

def index():
    print()
    print("="*100)
    print("Coding Fataka Home :)".center(100))
    print("="*100)
    print("\n1.All Courses\n2.Search Course\n3.Filter Courses\n4.exit")
    choice = int(input("Select one option:\t"))
    return choice


if __name__ == "__main__":
    while True:
        choice = index()
        if choice == 1:
            print("Loading all courses....")
            time.sleep(1)
            all_courses()
        elif choice == 2:
            search = input("Enter Course Name:\t")
            print(f"Searching for {search} courses....")
            time.sleep(1)
            search_course(search)
        elif choice == 3:
            handle_filteration()
        elif choice == 4:
            print("Exiting from the app")
            time.sleep(1)
            print("Thankyou for Choosing CodingFataka :)")
            break
        else:
            print("Select the option in between 1..4")


