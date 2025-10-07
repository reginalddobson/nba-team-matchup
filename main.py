import requests
import random
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")
HEADERS = {"Authorization": API_KEY} if API_KEY else {}


# Accessing API Player Pool

print("Fetching player data...")
url = "https://api.balldontlie.io/v1/players?per_page=100"
response = requests.get(url, headers=HEADERS)

if response.status_code != 200:
    print(f"Error fetching players: {response.status_code}")
    print("Response:", response.text[:300])
    exit()

data = response.json()
players = data["data"]
print(f"Fetched {len(players)} players successfully!")


# Grouping Players by Position

def group_by_position(players):
    guards = []
    forwards = []
    centers = []
    for p in players:
        pos = (p["position"] or "").upper()
        if "G" in pos:
            guards.append(p)
        elif "F" in pos:
            forwards.append(p)
        elif "C" in pos:
            centers.append(p)
    return guards, forwards, centers

guards, forwards, centers = group_by_position(players)


# Draft Teams by Position

def draft_team():
    team = []
    # Try to pick balanced players — fallback to random if not enough in category
    if len(guards) >= 2:
        team += random.sample(guards, 2)  # 2 guards
    else:
        team += random.sample(players, 2)
    if len(forwards) >= 2:
        team += random.sample(forwards, 2)  # 2 forwards
    else:
        team += random.sample(players, 2)
    if len(centers) >= 1:
        team += random.sample(centers, 1)  # 1 center
    else:
        team += random.sample(players, 1)
    return team

team1 = draft_team()
team2 = draft_team()


# Display Teams

def show_team(team, name):
    print(f"\n === {name} ===")
    for p in team:
        position = p['position'] or 'Unknown'
        print(f"{p['first_name']} {p['last_name']} ({position}) - {p['team']['full_name']}")

show_team(team1, "TEAM 1")
show_team(team2, "TEAM 2")


# Interpretive Result

print("\n Now it’s up to you guys to debate and decide — which team would win?")
print("If you want to take it a step further play 2k with your respective squad.")
