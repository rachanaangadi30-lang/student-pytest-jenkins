def get_student_details(name,usn,college,city,email):
    return f"Name: {name}, USN: {usn}, College: {college}, City: {city}, Email: {email}"

if __name__ == "__main__":
    print(
        get_student_details(
            "Ananya","01FE25BCA101","KLE Technological University","Hubballi","ananya12@gmail.com"
        )
    )