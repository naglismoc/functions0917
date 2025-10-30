import datetime
import math
import random

from polite import *
# import polite


def say_hi(): #nieko nepriima, nieko negrazina
    print("hi")

say_hi()

def say_hi_to(name): # priima, nieko negrazina
    print(f"hi {name}")

say_hi_to("Adomas")
say_hi_to("Veronika")

vardas = "Naglis"

say_hi_to(vardas)

def sim_pi(): #nieko nepriima, kazka grazina
    return 3.1415



pi_val = 3.14
print(pi_val)

print(sim_pi())

rnd_num = random.randint(3,14)

def sumavimas(a, b):#kazka priima, kazka grazina
    return a + b

print(sumavimas(617435,413687))


r = 20
print(sim_pi() * 20 * 20)

def make_initials(name, surname):
    return name[0] + surname[0]

print(make_initials("Naglis", "Mockevičius"))

n = "n"
m = "m"
make_initials(n, m)

def make_initials_v2(txt):#Joana Jakaterina Mažena Jokubov
    parts = txt.split()
    init = ""
    for pt in parts:
        init += pt[0]
    return init.upper()

print(make_initials_v2("Joana Jakaterina Mažena Jokubov"))

range(10)
range(10)

def calc_age(birth_year = datetime.date.today().year):#optional argument
    return datetime.date.today().year - birth_year


print(calc_age())


def print_info(name="", surname="", birth_year = 0):
    print(f'Mano vardas yra {name}, pavarde {surname}. gimimo metai {birth_year}')

print_info("Jurgis",'Vasiliauskas', 1997)
print_info("Jurgis",'Vasiliauskas')
print_info("Jurgis", birth_year=1997)

print(1,1,1,1,1,1,1,1,1,3, sep=" | ", end="\n\n\n")
print("=)")

def generate_rnd_str(length):
    symbols = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890'
    text = ''
    for i in range(length):
        min = 0
        max = len(symbols) - 1
        rnd_position = random.randint(min, max)
        text += symbols[rnd_position]
    return text




for i in range(0,15):
    rnd_str = generate_rnd_str(10)
    print(rnd_str)

for i in range(0,15):
    print(generate_rnd_str(10))

def be_polite():
    hi_morning()
    hi_day()
    hi_evening()
    hi_night()

be_polite()

