import random
import time

def wait(seconds=1):
    time.sleep(seconds)

def chance(percent):
    return random.randint(1, 100) <= percent
