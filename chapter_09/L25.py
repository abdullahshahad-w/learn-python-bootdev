def split_players_into_teams(players):
    even_player_list = players[::2]
    odd_player_list = players[1::2]

    return even_player_list, odd_player_list
