from CourseManager import *
import re

def handle_filteration():
    while True:
        print("Select Filters:")
        print("\t->1.TrainerName\n\t->2.Status\n\t->3.Rating\n\t->4.Price\n\t->5.Level\n\t->6.Language\n\t7.Go-Back")
        choice = int(input("Select the options:"))
        if choice == 1:
            trainer_name = input("\t->Enter The Trainer Name:")
            trainer_info, filtered_coures = filter_by_trainer_name(trainer_name)
            if trainer_info:
                display_trainer_information(trainer_info)
                if filtered_coures:
                    print("-"*100)
                    show_schema()
                    for course in filtered_coures:
                        display_course_information(course)
            else:
                print("- Trainer Not Found -".center(100, "$"))
        elif choice == 2:
            status = input("\t->Enter the Status:")
            filtered_coures = all_courses(status.capitalize(), display_course_info=False)
            print("-"*100)
            display_course_from_filtered_courses(filtered_coures)
        elif choice == 3:
            rating = float(input("Choose rating value:"))
            filtered_coures = filter_by_rating(rating)
            if filtered_coures:
                generate_heading(f"Courses Rated Morethan {rating}")
                display_course_from_filtered_courses(filtered_coures)
            else:
                print(f"- No Courses having {rating} rating -".center(100,"$"))
            
        elif choice == 4:
            starting = int(input("\t=> Enter starting price:"))
            ending = int(input("\t=> Enter ending price:"))
            filtered_coures = filter_by_price(starting, ending)
            if filtered_coures:
                generate_heading(f"Courses Ranges from {starting}Rs/- to {ending} Rs/-")
                display_course_from_filtered_courses(filtered_coures)
            else:
                print(f"- Zero Courses Available in between {starting} Rs/- and {ending} Rs/- ".center(100,"$"))
        
        elif choice ==5:
            "To Do"
        elif choice ==6:
            "To-Do"
        elif choice == 7:
            print("Going Back...!!:)")
            break
        else:
            print("Please select the option in between 1..7")


def display_trainer_information(trainer_info):
    # print(trainer_info)
    '''
    Display the trainer information in proper format for viewing in console
    # '''
    # generate_heading("Trainer Information")
    # for key, value in trainer_info:
    #     print(f"{key:50} {value:50}")
    pass

def generate_heading(content):
    print("="*100)
    print(f"{content.center(100)}")
    print("="*100)

def filter_by_trainer_name(trainer_name):
    courses = load_courses()
    trainer_involved_courses = []
    trainer_information = None
    pattern = re.compile(trainer_name, re.IGNORECASE)
    for course in courses.values():
        for trainer in course["Trainer_Details"]:
            if pattern.search(trainer["Name"]):
                trainer_involved_courses.append(course)
                trainer_information = trainer
                break
    return trainer_information, trainer_involved_courses

def filter_by_rating(rating= 0):
    courses = load_courses()
    filtered_courses = []
    for course in courses.values():
        if course["Rating"]>= rating:
            filtered_courses.append(course)
    return filtered_courses
        
def filter_by_price(starting =0, ending = 0):
    courses = load_courses()
    filtered_courses = []
    for course in courses.values():
        if starting <=course["Course_Fee"]<= ending:
            filtered_courses.append(course)
    return filtered_courses

def filter_by_level():
    pass

def filter_by_language():
    pass
