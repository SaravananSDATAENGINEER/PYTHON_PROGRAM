import numbers


class LISTTRYCATCH:
    def __init__(self):
        self.numbers = []

    def GETINPUTS(self):
        print("ENTER  How  MANY number needs to Add in the LIST")
        while True:
            try:
                self.count = int(input())
                if self.count <= 0:
                  raise valueError("The count must not be less than 0")
                break

            except ValueError as e:
                print("INPUT Error:" , e)

    def GETPROCESS(self):
        try:
            if self.count > 0:
                for i in range(self.count):
                    while True:
                        try:
                            print(f"Enter the number to be added in the list {i+1}")
                            number = int(input())
                            self.numbers.append(number)
                            break

                        except ValueError:
                            print("Enter the integers to add in the list")

            else:
                print("The numbers added in the list successfully")

        finally:
            print("The Input Process Completed Succesfully")

    def printlist(self):
        print("The added elements in the List are")
        print("\n")

        for i in range(self.count):
            print(self.numbers[i])

Obj1 = LISTTRYCATCH()
Obj1.GETINPUTS()
Obj1.GETPROCESS()
Obj1.printlist()


