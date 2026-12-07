from statistics import Statistics
from player_reader import PlayerReader
from matchers import QueryBuilder

def main():
    url = "https://studies.cs.helsinki.fi//nhlstats/2024-25/players.txt"
    reader = PlayerReader(url)
    stats = Statistics(reader)

    query = QueryBuilder()

    matcher1 = query.plays_in("NYR").has_at_least(10, "goals").has_fewer_than(20, "goals").build()

    for player in stats.matches(matcher1):
        print(player)
    print("\n")


    matcher2 = query.plays_in("MTL").has_at_least(40, "assists").has_fewer_than(40, "goals").build()

    for player in stats.matches(matcher2):
        print(player)




if __name__ == "__main__":
    main()
