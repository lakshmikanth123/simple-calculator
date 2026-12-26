# My Python Journey

import random

secret = random.randint(1, 10)
guess = int(input("1 nunchi 10 lopala oka number guess chey: "))

if guess == secret:
    print("Super bro! Nuvve gelichav!")
else:
    print("Ayyo tappu ayindi. Correct number:", secret)
