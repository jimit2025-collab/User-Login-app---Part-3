# Encapsulation is making something public or private.
# Inheratince is where the child can inherate attributes from the parent class.
# Polymorphism is where you use the same function in a different class. Absract polymorphisim will save your time and will save your work.
# Abstarct classes are classes that Cannot Be Instantiated, Define Abstract Methods, Provide a Template you must use the abc, and use  @abstractmethod
import random
def mainloop():
    secret_number=random.randint(1, 100)

    print("welcome to the random generator game")
    print("i am thinking of a number between 1-100 can u guess it")

    while True:
        guess=int(input("enter ur guess:"))

        if guess<secret_number:
            print("to low try again")
        elif guess>secret_number:
            print("to high try again")
        else:
            print("congrats u got it")
            option = input("Would u like to play again:")
            if option.lower() == "yes":
                mainloop()
            elif option.lower() == "no":
                print("Ok thank you for playing the game")
                break
            else:
                print("Invaild option")
mainloop()