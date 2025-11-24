import requests
from random import choice
from pyfiglet import figlet_format

header = figlet_format("Dad Joke 2000", font="slant")
print(header)

search_term = input("Enter a topic for your dad joke: ").strip()
fallback_url = "https://icanhazdadjoke.com/"
search_url = "https://icanhazdadjoke.com/search"
timeout = 10
headers = {"Accept": "application/json", "User-Agent": "Dad-bot 1.0"}
params = {"term": search_term}

try:
    joke_response = requests.get(search_url, headers=headers, params=params, timeout=timeout).json()  # getting a joke
    total_jokes = joke_response.get("total_jokes", 0)
    jokes_list = joke_response.get("results", [])
    if total_jokes == 0:
        print("No jokes were returned for the topic you provided, here's a random joke though: ")
        fallback_joke = requests.get(fallback_url, headers=headers, timeout=timeout).json()
        print(fallback_joke['joke'])
    else:
        print(f"searching for dad jokes about {search_term} ...............")
        print(f"Found {total_jokes} joke{'s' if total_jokes > 1 else ''}, here's one: ")
        print(choice(jokes_list)['joke'])
except requests.exceptions.RequestException:
    print("No internet or server down. Check your connection!")
except Exception:
    print("Something went wrong!!!!")
