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

def generate_heading(content):
    print("="*100)
    print(f"{content.center(100)}")
    print("="*100)

def show_schema(top_border= False):
    if top_border:
        print("-"*100)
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

def all_courses():
    all_courses_data = load_courses()
    generate_heading("All Courses Catalog")
    show_schema()
    display_course_from_filtered_courses(all_courses_data)

def search_course(search):
    matched_courses = []
    courses = load_courses()
    for course in courses.values():
        if re.search(search, course["Title"], re.IGNORECASE):
            matched_courses.append(course)
    generate_heading("Search Results")
    if matched_courses:
        show_schema()
        for course in matched_courses:
            display_course_information(course)
        return matched_courses
    else:
        print("No Matched Results".center(100))
        return []

def show_course():
    pass

if __name__=="__main__":
    all_courses()
    search_course("Python")
