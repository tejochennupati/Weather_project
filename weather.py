# ----------------------------------------------------
# 1. LOADING TOOLS
# ----------------------------------------------------
# This brings in the "requests" tool we downloaded earlier. 
# It allows Python to talk to the internet.
import requests


# ----------------------------------------------------
# 2. THE WELCOME SCREEN
# ----------------------------------------------------
# This prints text directly onto your terminal screen.
print("--- Weather Project Sandbox ---")


# ----------------------------------------------------
# 3. ASKING THE USER FOR INPUT
# ----------------------------------------------------
# input() stops the program and waits for you to type something.
# Whatever you type gets saved inside a variable container called "city".
city = input("Enter city name: ")


# ----------------------------------------------------
# 4. BUILDING THE INTERNET LINK (URL)
# ----------------------------------------------------
# We create a link to a free weather server (wttr.in).
# The {city} part automatically plugs in whatever city you typed.
url = f"https://wttr.in/{city}?format=3"


# ----------------------------------------------------
# 5. FETCHING DATA & HANDLING ERRORS
# ----------------------------------------------------
# "try" tells Python: "Attempt to run this next block of code safely."
try:
    
    # Send a request over the internet to the link we built
    response = requests.get(url)
    
    # Print a tiny header on the screen
    print("\nLive Weather Status:")
    
    # response.text is the actual weather data sent back from the website.
    # .strip() cleans up any messy blank spaces at the edges.
    print(response.text.strip())

# "except" is the backup plan. If the internet fails or the server is down,
# it runs this code instead of crashing your laptop.
except:
    print("\nCould not connect to fetch weather data.") 