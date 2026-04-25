import random
import string
import data.data

def generate_random_string(length=10):
    return ''.join(random.choice(string.ascii_lowercase) for i in range(length))

def generate_random_email():
    return generate_random_string() + "@example.com"

def generate_random_number():
    return random.randint(1, 1000)

def pick_random_category(categories):
    return random.choice(categories)

def pick_random_city(cities):
    return random.choice(cities)

def pick_random_condition(conditions):
    return random.choice(conditions)