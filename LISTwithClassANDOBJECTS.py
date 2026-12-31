class pythonlistdemo:
    def __init__(self):
        self.numbers =[]


    def getinputs(self):
        print("Enter the numbers you would like to add:")
        self.count=int(input())

    def process(self):
        print("Enter the numbers one by to add in the list:")

        for i in range(self.count):
            print(f"enter the Number to insert at {i +1}" )
            number = input()
            self.numbers.append(number)


    def printlist(self):
        print("Enter Number in the list are ")
        print("\n")
        for i in self.numbers:
            print(i)

object1 =pythonlistdemo()

object1.getinputs()
object1.process()
object1.printlist()

