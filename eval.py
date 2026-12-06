from tools import get_student_subject_marks


def test_subject_marks():

    result = get_student_subject_marks("Isaac")

    assert result["student"] == "Isaac"

    assert result["subjects"]["Mathematics"] == 80

    assert result["subjects"]["English"] == 75

    assert result["subjects"]["Science"] == 81

    print("PASS: Student subject marks")


test_subject_marks()