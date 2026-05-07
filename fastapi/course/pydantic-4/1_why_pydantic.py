
def insert_patient(name:str,age:int):

    if type(name) == str and type(age) == int :
        if age < 0:
            raise ValueError('age can not be negative')
        else:
            print(name)
            print(age)
            print("insert")

    else:
        raise TypeError('Incorrect data type')

insert_patient("jay","27")


def update_patient(name:str,age:int):

    if type(name) == str and type(age) == int :
        print(name)
        print(age)
        print("update")

    else:
        raise TypeError('Incorrect data type')
