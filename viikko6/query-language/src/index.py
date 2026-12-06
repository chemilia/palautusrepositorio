from statistics import Statistics
from query_parser import parse_query
from player_reader import PlayerReader
#from matchers import All, And, HasAtLeast, Not, Or, PlaysIn, HasFewerThan
from query_builder import QueryBuilder

def main():
    url = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
    reader = PlayerReader(url)
    stats = Statistics(reader)

    # Kaikki pelaajat
    #matcher = query.build()

    # Pelaajat NYR-joukkueesta
    #matcher = (
    #    QueryBuilder()
    #    .plays_in("NYR")
    #    .build()
    #)

    # NYR-pelaajat, joilla 10–19 maalia
    #matcher = (
    #    QueryBuilder()
    #    .plays_in("NYR")
    #    .has_at_least(10, "goals")
    #    .has_fewer_than(20, "goals")
    #    .build()
    #)

    #for player in stats.matches(matcher):
    #    print(player)

    matcher1 = (
        QueryBuilder()
        .one_of(
            QueryBuilder()
            .plays_in("PHI")
            .has_at_least(10, "assists")
            .has_fewer_than(10, "goals")
            .build(),
            QueryBuilder()
            .plays_in("EDM")
            .has_at_least(50, "points")
            .build()
        )
        .build()
    )

    for player1 in stats.matches(matcher1):
        print(player1)
    print("--------------------------------------------------")
    matcher = parse_query("team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50")

    for player in stats.matches(matcher):
        print(player)

if __name__ == "__main__":
    main()
