showtime_movie = {'The Hunger Games':'11:00 AM',
                  'How to Rob a Bank':'2:00 PM',
                  'Ebenezer':'5:00 PM','I play rocky':'8:00 PM'}

print('Here is the lsit of movies we are playing: \n')
for key in showtime_movie:
    print(key)

movie = input("Enter the name of the movie for which you want to know the showtime:\n")

showtime = showtime_movie.get(movie)

if showtime:
    print('The showtime for the ' + movie + " " + 'is' + " " + showtime )
else:
    print("The requested movie isn't playing")    