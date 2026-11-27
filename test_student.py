from student import get_student_details

def test_student_details():
    expected = (
        "Name: Ananya, USN: 01FE25BCA101, College: KLE Technological University, City: Hubballi, Email: ananya12@gmail.com"
    )
    assert(
        get_student_details(
            "Ananya","01FE25BCA101","KLE Technological University","Hubballi","ananya12@gmail.com"
        ) == expected
    )