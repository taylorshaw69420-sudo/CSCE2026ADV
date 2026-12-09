# NOTE: You may not post any or all of this code online
# NOTE: do not change the imports
import requests

# NOTE: do not change this class
class disney_song:
    def __init__(self, rank, title, movie, year, lyrics):
        self.rank = rank
        self.title = title
        self.movie = movie
        self.year = year
        self.lyrics = lyrics

# NOTE: do not change these lines of code
response = requests.get('https://raw.githubusercontent.com/hxchua/datadoubleconfirm/master/datasets/DisneySongs25.csv')
text_lines = response.text.split('\n')

# NOTE: do not change these lines of code
song_list = []
for song_record in text_lines:
    song_details = song_record.split(',', 4)
    if len(song_details) > 4:
        song_rank = song_details[0].strip()
        song_title = song_details[1].strip()
        song_movie = song_details[2].strip()
        song_year = song_details[3].strip()
        song_lyrics = song_details[4].strip()
        new_song = disney_song(song_rank, song_title, song_movie, song_year, song_lyrics)
        song_list.append(new_song)
# song_list is now full
print("Found {} songs in the list".format(len(song_list)-1))
# NOTE: do not change any of the code above this line

# NOTE: you do NOT need to add any try-except code (not necessary)
#       Hint: not even for the header row

# TODO: The code below must print the EXACT output listed at the bottom
#       However, there are 12 bugs in the code. Find and fix them.
#       You may NOT hard-code any outputs. That's cheating.

# variables used by the output
char_count = 0          # number: running count of all characters
movie_count = {}        # dictionary: movie title paired with the number of songs per title
earliest_year = 9999    # number: year of the earliest song (lowest number)
earliest_song = ''      # string: title of the earliest song
latest_year = 0         # number: year of the latest song (highest number)
latest_song = ''        # string: title of the latest song

song_list.pop(0)

for song in song_list:
    # calculate the average
    char_count += len(song.lyrics)

    # count the number of songs per movie
    if song.movie in movie_count:
        # 2nd, 3rd, 4th, etc. song from the same movie
        movie_count[song.movie] += 1
    else:
        # first time a song from this movie is found in the list
        movie_count[song.movie] = 1
    
    # we use the "song.year" property several times, so save it in a variable
    year = int(song.year)
    # find the latest released song
    if year > latest_year:
        latest_song = song.title
        latest_year = year
    # find the earliest released song
    if year < earliest_year:
        earliest_song = song.title
        earliest_year = year

print("The earliest movie song is: '{}' from {}".format(earliest_song, earliest_year))
print("The latest movie song is: '{}' from {}".format(latest_song, latest_year))
print('The following movies have the most songs that are ranked:')
max_songs = max(movie_count.values())
for key, val in movie_count.items():
    if val == max_songs:
        print("\t'{}' has {} songs".format(key, val))
avg = char_count / len(song_list)
print('The following songs have lyrics longer than average ({}):'.format(avg))
for song in song_list:
    if len(song.lyrics) > avg:
        print("\t'{}' from {}".format(song.title, song.movie))

# The output must match the following EXACTLY (18 lines):
# Found 25 songs in the list
# The earliest movie song is: 'Some Day My Prince Will Come' from 1937
# The latest movie song is: 'Let it Go' from 2013
# The following movies have the most songs that are ranked:
#         'The Lion King' has 3 songs
#         'The Little Mermaid' has 3 songs
# The following songs have lyrics longer than average (1046.72):
#         'Go the Distance' from Hercules
#         'I 2 I' from A Goofy Movie
#         'What's This?' from The Nightmare before Christmas
#         'Kiss the Girl' from The Little Mermaid
#         'You'll Be in My Heart' from Tarzan
#         'I Just Can't Wait to Be King' from The Lion King
#         'Under the Sea' from The Little Mermaid
#         'Part of Your World' from The Little Mermaid
#         'Be Our Guest' from Beauty & the Beast
#         'Let it Go' from Frozen
#         'A Whole New World' from Aladdin