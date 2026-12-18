
from database import get_teams, get_matches


def calculate_rankings():

    teams = get_teams()
    matches = get_matches()

    rankings = []

    for team in teams:

        team_name = team[1]

        played = 0
        won = 0
        lost = 0
        tied = 0
        points = 0

        for match in matches:

            team1 = match[1]
            team2 = match[2]
            score1 = match[3]
            score2 = match[4]
            status = match[5]

            if status != "Completed":
                continue

            if team_name == team1 or team_name == team2:

                played += 1

                if score1 == score2:
                    tied += 1
                    points += 1

                elif (team_name == team1 and score1 > score2) or \
                     (team_name == team2 and score2 > score1):

                    won += 1
                    points += 2

                else:
                    lost += 1

        rankings.append({
            "Team": team_name,
            "Played": played,
            "Won": won,
            "Lost": lost,
            "Tied": tied,
            "Points": points
        })

    rankings.sort(
        key=lambda x: (x["Points"], x["Won"]),
        reverse=True
    )

    for index, team in enumerate(rankings):
        team["Rank"] = index + 1

    return rankings
