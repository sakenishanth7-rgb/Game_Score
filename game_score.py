name = str(input("Player name: "))
no_of_games = int(input("Enter no.of Games Played: "))
total_score = int(input("Total Scored Achived: "))

average = total_score / no_of_games

print(f'Player: {name}\n\nGames Played: {no_of_games}\n\nTotal Score: {total_score}\n\nAverage Score: {average}')
