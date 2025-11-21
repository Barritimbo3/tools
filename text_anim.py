import pyfiglet
import time
import sys
from colorama import Fore, init


text = pyfiglet.figlet_format("Barri timbo Developper Python ")

for char in text:
    sys.stdout.write(Fore.GREEN+ char)
    sys.stdout.flush()
    time.sleep(0.04)
print()











