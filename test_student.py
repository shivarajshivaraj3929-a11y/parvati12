
from student import student_details


def test_student_name():
    result = student_details(
        "Parvati", "2KL23BC001",
        "KLE Technological University", "Hubli"
    )
    assert result["Name"] == "Parvati"


def test_student_usn():
    result = student_details(
        "Parvati", "2KL23BC001",
        "KLE Technological University", "Hubli"
    )
    assert result["USN"] == "2KL23BC001"


def test_college_name():
    result = student_details(
        "Parvati", "2KL23BC001",
        "KLE Technological University", "Hubli"
    )
    assert result["College"] == "KLE Technological University"


def test_student_city():
    result = student_details(
        "Parvati", "2KL23BC001",
        "KLE Technological University", "Hubli"
    )
    assert result["City"] == "Hubli"
