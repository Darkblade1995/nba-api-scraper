from requests import get
from pprint import PrettyPrinter


BASE_URL = "https://cdn.nba.com/static/json/liveData/scoreboard"
ALL_JSON = "/todaysScoreboard_00.json"

def fetch_scoreboard():
    return get(BASE_URL + ALL_JSON).json()

def get_games(data):
    return data['scoreboard']['games']

data = fetch_scoreboard()
games = get_games(data)

for game in games:
    home = game['homeTeam']['teamTricode']
    away = game['awayTeam']['teamTricode']
    status = game['gameStatusText']
    time = game['gameTimeUTC']

home_score = game['homeTeam']['score']
away_score = game['awayTeam']['score']

print("-----------------------------------")
print(f"{home} vs {away}")
print(f"{home_score} - {away_score}")
print(f"{status} - {time}")


