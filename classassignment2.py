
class MultipleFunctions():

    def Subfields():
        print("Sub-fields in AI are:")
        list = ["Machine Learning",
                "Neural Networks",
                "Vision",
                "Robotics",
                "Speech Processing",
                "Natural Language Processing"]
        for field in list:
            print(field)

    def oddeven():
        num = int(input("enter the number:"))
        if (num % 2) == 1:
            print("odd no")
            msg = "odd no"
        else:
            print("even no")
            msg = "even no"
        return msg

    def ELIGIBLITY():
        gender = input("Your Gender:").lower()
        age = int(input("Your Age:"))

        if gender == "male":
            if age >= 21:
                print("ELIGIBLE")
                ELIGIBLITY = "ELIGIBLE"
            else:
                print("NOT ELIGIBLE")
                ELIGIBLITY = "NOT ELIGIBLE"

        elif gender == "female":
            if age >= 18:
                print("ELIGIBLE")
                ELIGIBLITY = "ELIGIBLE"
            else:
                print("NOT ELIGIBLE")
                ELIGIBLITY = "NOT ELIGIBLE"

        else:
            print("Invalid Gender")
            ELIGIBLITY = "Invalid Gender"

        return ELIGIBLITY

    def percentage():
        subject1 = int(input("subject1="))
        subject2 = int(input("subject2="))
        subject3 = int(input("subject3="))
        subject4 = int(input("subject4="))
        subject5 = int(input("subject5="))

        total = subject1 + subject2 + subject3 + subject4 + subject5
        print(total)

        marks = total
        percentage = total / 500 * 100
        print(percentage)
        marks = percentage
        return marks

    def triangle():
        height = int(input("height:"))
        Breadth = int(input("Breadth:"))
        area = (height * Breadth / 2)

        print("Area formula: (height*Breadth/2)")
        print("Area of Triangle:", area)

        height1 = int(input("height1:"))
        height2 = int(input("height2:"))
        Breadth = int(input("Breadth:"))

        Perimeter = (height1 + height2 + Breadth)

        print("Perimeter formula: Height1+Height2+Breadth")
        print("Perimeter of Triangle:", Perimeter)
