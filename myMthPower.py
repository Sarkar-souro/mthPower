# in this code, we are going to find the mth power of a fuzzy set using logging, decorators
#  and functions

import logging

logging.basicConfig(
    filename = "mthPower.log",
    level = logging.ERROR,
    format = "%(asctime)s - %(levelname)s - %(message)s"
)

def validator(func: object) -> object:
    def wrapper():
        fuzzy_set: dict = {}
        while True:
            try:
                n: int = int(input("Enter the number of elements in the fuzzy set: "))
                break
            except ValueError:
                print("Enter a valid integer")
                logging.error("The user tried to enter a non-integer value for number of elements")
        
        count: int = 0

        while count < n:
            element: str = input("Enter the element: ")

            if element in fuzzy_set:
                print("The element already exists in the fuzzy set")
                logging.error("The user tried to add an existing element in the fuzzy set")
                continue

            try:
                membership: float = float(input("Enter the membership value: "))
            except ValueError:
                print("The membership value must be a number")
                logging.error("The user tried to enter a non-numeric membership value")
                continue
            if 0 <= membership <= 1:
                fuzzy_set[element] = membership
                count += 1
            else:
                print("The membership value must be between 0 and 1")
                logging.error("The user tried to enter a mebership value not between 0 and 1")
                continue
        return func(fuzzy_set)
    return wrapper

@validator
def fuzzy_set_A(fuzzy_set: dict) -> dict:
    return fuzzy_set
def mth_power(fuzzy_set_A: dict) -> dict:
    mth_power_set: dict = {}
    while True:
        try:
            m: int = int(input("Enter the mth power of the fuzzy set: "))
            break
        except ValueError:
            print("Enter a valid integer")
            logging.error("The user tried to enter a non-integer value for the mth power")
    
    for key, value in fuzzy_set_A.items():
        mth_power_set[key] = round(value ** m, 2)
    return mth_power_set

if __name__ == "__main__":
    fsA: dict = fuzzy_set_A()
    print("The fuzzy set A: ", fsA)
    print("The mth power of the fuzzy set A is: ", mth_power(fsA))
