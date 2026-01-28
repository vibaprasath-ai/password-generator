import random

def password(concate):
    print("\tPASSWORD GRENERATOR")
    lenght=10
    choice=random.sample(concate,lenght)
    joining=''.join(choice)
    print("\npassword generated:",joining)

alhapbet="abcdefghijklmnopqrstuvwxyz"
caps="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
number="1234567890"
symbols="!@#$&"
add=alhapbet+caps+number+symbols
password(add)