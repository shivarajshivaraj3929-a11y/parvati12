
def student_details(name, usn, college, city):
    student = {
        "Name": name,
        "USN": usn,
        "College": college,
        "City": city
    }
    return student


if __name__ == "__main__":
    name = input("Enter Student Name: ")
    usn = input("Enter USN: ")
    college = input("Enter College Name: ")
    city = input("Enter City: ")

    details = student_details(name, usn, college, city)

    print("\nStudent Details")
    print("Name:", details["Name"])
    print("USN:", details["USN"])
    print("College:", details["College"])
    print("City:", details["City"])
