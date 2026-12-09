# The purpose of this lab is to demonstrate mastery of classes, IO, and debugging

import requests


class disney_song:
    def __init__(self, rank, title, movie, year, lyrics):
        self.rank = rank
        self.title = title
        self.movie = movie
        self.year = year
        self.lyrics = lyrics


response = requests.get('https://raw.githubusercontent.com/hxchua/datadoubleconfirm/master/datasets/DisneySongs25.csv')
text_lines = response.text.split('\n')

song_list = []
for song_record in text_lines:
    song_details = song_record.split(',', 4)  # maxsplit for the lyrics
    if len(song_details) > 4:
        song_rank = song_details[0].strip()
        song_title = song_details[1].strip()
        song_movie = song_details[2].strip()
        song_year = song_details[3].strip()
        song_lyrics = song_details[4].strip()
        new_song = disney_song(song_rank, song_title, song_movie, song_year, song_lyrics)
        song_list.append(new_song)
# song_list is now full
print("Found {} songs in the list".format(len(song_list) - 1))

# NOTE: use these variables to complete the tasks below
longest_lyrics = 0             # length of the longest lyrics
long_lyr_song = ''             # name of the song with the longest lyrics
shortest_lyrics = float('inf') # length of the shortest lyrics
short_lyr_song = ''            # name of the song with the shortest lyrics
lyr_char_count = 0             # total number of characters in all songs

# loop through the list, skipping the header line (index 0)
valid_songs = song_list[1:]
for song in valid_songs:
    length = len(song.lyrics)
    lyr_char_count += length

    if length < shortest_lyrics:
        shortest_lyrics = length
        short_lyr_song = song.title

    if length > longest_lyrics:
        longest_lyrics = length
        long_lyr_song = song.title

avg_lyric_len = lyr_char_count / len(valid_songs)

# done with the loop
print('The longest song is: ' + long_lyr_song)
print('The shortest song is: ' + short_lyr_song)
print('The average lyric length is: {:.2f}'.format(avg_lyric_len))
