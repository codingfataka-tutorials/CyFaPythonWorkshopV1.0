import json
import re

FORMAT = "{:<35}{:<15}{:^15}{:^15}{:^10}"

def display_course_information(course):
    print(FORMAT.format(
        course["Title"],
        course["Duration"],
        f"₹{course["Course_Fee"]}",
        course["Status"],
        course["Rating"]
    ))
    print("-"*100)

def load_courses():
    '''
    This method helps to load the all courses from the CoursesData.json file and return the dictionary
    '''
    with open("Data\CoursesData.json", "r") as file:
        return json.load(file)

def show_schema():
    print(FORMAT.format(
        "Title",
        "Duration",
        "Course_Fee",
        "Status",
        "Rating"
    ))
    print("-"*100)

def display_course_from_filtered_courses(courses):
    show_schema()
    if isinstance(courses, list):
        for course in courses:
            display_course_information(course)
    else:
        for course in courses.values():
            display_course_information(course)

def all_courses(status= None, display_course_info= True):
    all_courses_data = load_courses()
    if display_course_info:
        print("="*100)
        print(f"All {status+" Courses" if status else "Courses" } Catalog".center(100))
        print("="*100)
        show_schema()
    filtered_courses = []
    for course in all_courses_data.values():
        if status:
            if status == course["Status"]:
                filtered_courses.append(course)
            else:
                continue
        if display_course_info:
            display_course_information(course)

    return filtered_courses if status else all_courses

def search_course(search):
    matched_courses = []
    courses = load_courses()
    for course in courses.values():
        if re.search(search, course["Title"], re.IGNORECASE):
            matched_courses.append(course)
    print("="*100)
    print("Seach Results".center(100))
    print("="*100)
    if matched_courses:
        show_schema()
        for course in matched_courses:
            display_course_information(course)
        return matched_courses
    else:
        print("No Matched Results".center(100))
        return []

def sort_courses(params):
    pass

def show_course():
    pass

if __name__=="__main__":
    all_courses()
    search_course("Python")
