def get_student_details(name,usn,college,city):
    return f"Name: {name}, USN: {usn}, College: {college}, City: {city}"

if __name__ == "__main__":
    print(
        get_student_details(
            "Ananya","01FE25BCA101","KLE Technological University","Hubballi"
        )
    )