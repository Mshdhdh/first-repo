liked_songs = {
  "Bad Habits": "Ed Sheeran",
  "I'm Just Ken": "Ryan Gosling",
  "Mastermind": "Taylor Swift",
  "Uptown Funk": "Mark Ronson ft. Bruno Mars",
  "Ghost": "Justin Bieber"
}

def write_liked_songs_to_file(songs, file_name):
  with open('english_songs.txt','w') as file:
    file.write('Liked Songs:\n')
    for song,artist in liked_songs.items():
       file.write(f' {song} by {artist}\n')

write_liked_songs_to_file(liked_songs,'english_songs.txt')