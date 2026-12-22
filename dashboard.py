# import da libraries 
import time 
import os

speed = 0.5 
shields = 100 
phaser_charge = 100 


def dashboard():
     print("=== Ship status ===")
     print(f"{'Speed:': <15}{speed}C")
     print(f"{'Shields:': <15}{shields}%")
     print(f"{'Phaser charge:': <15}{phaser_charge}%")

def flicker(flickers):
     for _ in range(flickers):
      os.system("clear")
      time.sleep(0.15)
      dashboard()
      time.sleep(0.15)

name = input("State your name: ")
print(f"Welcome Captain {name}")
dashboard()


while True:
         mission = input("We have recieved distress calls from Vulcan and the USS Titan has lost communication with starfleet, what mission is desirable to you. 1 or 2? ")
         if mission == "1" or mission == "2":
             break
         else:
              print("The answer is invalid, re-enter answer.")
         
if mission == "1":
    print(f"Got it Captain {name}, calculating route to Vulcan. Ready for warp.")
elif mission == "2":
    print(f"Got it Captain {name}, calculating route to USS Titan. Ready for warp.")       

choice = input(f"A possible wormhole has been detected. You have 2 options: \n 1. Continue to Vulcan \n 2. Investigate the possible wormhole ")


if choice == "1":
     print("Confirmed, continuing warp to Vulcan.")
elif choice == "2":
     print("Adjusting route to visit sightng of a wormhole.")
     time.sleep(0.5)
     print("Sensors are detecting a surge")
     time.sleep(3)
     dashboard()
     flicker(5)
     time.sleep(0.5)
     print("Immense radiation is damaging shields...")
     time.sleep(3)
     print("Electronic systems shutting down, rerouting power to emergency generator...")
     time.sleep(0.5)
     print("Systems are now stable, although shields have taken significant damage from gamma radiation.")
     time.sleep(4)
     shields = shields - 20 
     dashboard()