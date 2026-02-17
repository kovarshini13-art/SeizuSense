import random

def get_sensor_data():
    heart_rate = random.randint(60, 160)
    movement = random.randint(1, 12)
    return heart_rate, movement
