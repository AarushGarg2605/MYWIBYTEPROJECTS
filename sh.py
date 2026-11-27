import csv

print("Welcome to the Sports Heros project")
print('We are going to do some analysis on Wimbledon and French Open Men\'s singles champions')
print('Please see the file analysis.dat for the results')
answer = input("Would you like to have the results sorted in a country centric manner? (Y/N): ")




































































































































































def print_line(report_line):
    filename = 'analysis.dat'
    with open(filename, mode ='a') as file:
        file.write(report_line)


def print_table(table):
    filename = 'analysis.dat'
    with open(filename, mode ='a') as file:
        all_keys = list(table[0].keys())

        keys_line = ''
        for key in all_keys:
            keys_line = keys_line + key + (20 - len(key))*' '
            
        file.write(keys_line + '\n')

        for data in table:
            values_line = ''
            for values in data.values():
                values_line = values_line + str(values) + (20-len(str(values)))*' '

            file.write(values_line + '\n')


def initialize():
    filename = 'analysis.dat'
    with open(filename, mode ='w') as file:
        file.write('Analysis Results \n\n')


def print_set(winner_set):
    filename = 'analysis.dat'
    with open(filename, mode ='a') as file:
        for winner in winner_set:
           file.write(winner + ' , ')
        file.write('\n\n')


def readcsvdata(tournament_name):
    filename = tournament_name + '.csv'
    with open(filename, mode ='r') as file:
        csvFile = csv.DictReader(file)
        tournament_data = list(csvFile)
    return tournament_data


def reorder(winners_info_list):
    winners_info_list.sort(key=lambda x: x['Times Won'], reverse=True)
    return winners_info_list


def analyze(tname, tdata):
    winners_list = []
    countrieslist = []
    
    for winner in tdata:
        winners_list.append(winner['Champion'])
        countrieslist.append(winner['Country'])

    winners_set = set(winners_list)

    print_line('Reporting for ' + tname + '\n' )
    print_line('Total Winners : ' + str(len(winners_list)) + '\n')
    print_line('Unique Winners : ' + str(len(winners_set)) + '\n')
    
    winners_info_list = []  
    for player in winners_set:
        player_info = {}
        selected = [chosen for chosen in tdata if chosen['Champion'] == player]
        player_info['Name'] = player
        player_info['Country'] = selected[0]['Country']
        player_info['Times Won'] = len(selected)
        player_info['Years Won'] = []
        for kk in selected:
            player_info['Years Won'].append(kk['Year'])

        winners_info_list.append(player_info)

    winners_info_list = reorder(winners_info_list)
    

    countries_info_list = []
    for player in winners_set:
        country_info = {}
        selected = [chosen for chosen in tdata if chosen['Champion'] == player]
        country_info['Country'] = selected[0]['Country']
        country_info['Times Won'] = len(selected)
        country_info['Years Won'] = []
        for kk in selected:
            country_info['Years Won'].append(kk['Year'])
        countries_info_list.append(country_info)

    countries_info_list = reorder(countries_info_list)
    
    if answer.lower() == 'y':
        print_line('The results are sorted in a country centric manner \n')
        print_table(countries_info_list)
    else:
        print_line('The results are sorted in a player centric manner \n')
        print_table(winners_info_list)
    
    mto_winners_set = set()
    for player in winners_set:
        mto_winners_set.add(player)

    for player in winners_set:
        selected = [chosen for chosen in winners_info_list if chosen['Name'] == player]
        if selected and selected[0]['Times Won'] == 1:
            mto_winners_set.remove(player)

    return winners_set, mto_winners_set




def comparative_analysis(winner_set1, winner_set2):
    winners_eitheror = winner_set1 | winner_set2
    winners_both = winner_set1 & winner_set2
    
    winners_only1 = winner_set1 - winner_set2
    winners_only2 = winner_set2 - winner_set1
    
    winners_onlyone_notboth = winner_set1 ^ winner_set2

    print_line('----------------------------------------\n')
    print_line('COMPARATIVE ANALYSIS\n')
    print_line('----------------------------------------\n')

    print_line('Winners (Either/Or): ' + str(len(winners_eitheror)) + '\n')
    print_line('These are: \n')
    print_set(winners_eitheror)
    
    print_line('Winners (Both): ' + str(len(winners_both)) + '\n')
    print_line('These are: \n')
    print_set(winners_both)
    
    print_line('Winners (Only 1, not both): ' + str(len(winners_onlyone_notboth)) + '\n')
    print_line('These are: \n')
    print_set(winners_onlyone_notboth)

    print_line('Winners (Only Wimbledon, not French Open): ' + str(len(winners_only1)) + '\n')
    print_line('These are: \n')
    print_set(winners_only1)

    print_line('Winners (Only French Open, not Wimbledon): ' + str(len(winners_only2)) + '\n')
    print_line('These are: \n')
    print_set(winners_only2)



def analyze_decades(tname, tdata):
    decades_count = {}
    for entry in tdata:
        year = int(entry['Year'])
        decade = (year // 10) * 10
        decade_label = f"{decade}s"
        decades_count[decade_label] = decades_count.get(decade_label, 0) + 1

   
    for decade, count in sorted(decades_count.items()):
        print_line(f"{decade}: {count} tournaments\n")
    print_line('\n')


def print_dual_champions_summary(winner_set1, winner_set2, tdata1, tdata2):
    both_winners = winner_set1 & winner_set2
    
  
    
    for player in sorted(both_winners):
        wimb_wins = len([x for x in tdata1 if x['Champion'] == player])
        french_wins = len([x for x in tdata2 if x['Champion'] == player])
        total_wins = wimb_wins + french_wins
        print_line(f"{player} -> Wimbledon: {wimb_wins}, French Open: {french_wins} | Total: {total_wins}\n")
    print_line('\n')



def country_dominance_analysis(tname, tdata):
    country_counts = {}
    for entry in tdata:
        country = entry['Country']
        country_counts[country] = country_counts.get(country, 0) + 1
        
    sorted_countries = sorted(country_counts.items(), key=lambda x: x[1], reverse=True)


    for country, count in sorted_countries:
        print_line(f"{country}: {count} titles\n")
    print_line('\n')
    try:
        dominant_country, dominant_count = sorted_countries[0]
        print_line(f"The most dominant country in {tname} is {dominant_country} with {dominant_count} titles.\n\n")
    except IndexError:
        print_line(f"No data available to determine the most dominant country in {tname}.\n\n")# ihad to do this otherwise it wouldnt work


def find_longest_streak(tname, tdata):
    sorted_data = sorted(tdata, key=lambda x: int(x['Year']))
    
    current_player = None
    current_streak = 0
    max_streak = 0
    streak_player = None
    
    for entry in sorted_data:
        player = entry['Champion']
        if player == current_player:
            current_streak += 1
        else:
            current_player = player
            current_streak = 1
        
        if current_streak > max_streak:
            max_streak = current_streak
            streak_player = player



    print_line(f"{streak_player} holds the record with {max_streak} consecutive titles in {tname} !\n\n")
    

initialize()

wimbledon_data = readcsvdata('Wimbledon')
frenchopen_data = readcsvdata('FrenchOpen')

wimbledon_winners, wimbledon_mto_winners = analyze('Wimbledon', wimbledon_data)
frenchopen_winners, frenchopen_mto_winners = analyze('French Open', frenchopen_data)

comparative_analysis(wimbledon_winners, frenchopen_winners)














analyze_decades('Wimbledon', wimbledon_data)
analyze_decades('French Open', frenchopen_data)
print_dual_champions_summary(wimbledon_winners, frenchopen_winners, wimbledon_data, frenchopen_data)
country_dominance_analysis('Wimbledon', wimbledon_data)




































































country_dominance_analysis('French Open', frenchopen_data)


































































































find_longest_streak('Wimbledon', wimbledon_data)











































































find_longest_streak('French Open', frenchopen_data)




































































print("Analysis complete! Check 'analysis.dat' for the comprehensive outputs.")