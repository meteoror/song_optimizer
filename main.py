import math

songlist = """Flaurrr - 2:44
Pole - 2:34
Murderous - 3:28
ELECTRIC - 2:13
Bound2U - 2:56
Dirty girl - 3:10
RADIO (feat. Kim Petras) - 3:10
Satellites - 3:31
Creep - 4:00
Afterlife - 2:49
Gutted - 3:26
Light Leak - 3:35
Faster - 3:36
Pop Sound - 2:51
Detour - 2:36
DTLA - 3:20
I Like Ur Look - 2:51
Check It - 1:51
Need For Speed - 3:15
101 - 3:14
Bitch Ball Out - 2:09
Freak It - 3:05
What a Night - 2:33"""

SIDE_LENGTH = 1035

'''
VALUES FOR PRESSINGS:
12-inch	/ 33⅓ RPM / 960–1,200 s / 1,320 – 1,500 s
12-inch	/ 45  RPM /  360–720 s  / 900 s
10-inch	/ 33⅓ RPM /  540–810 s  / 840 s
10-inch	/ 45  RPM /  480–600 s  / 600 s
7-inch	/ 45  RPM /  180–210 s  / 270 – 300 s
'''


class Song:
    def __init__(self, name, length):
        self.name = name
        self.length = length

    def __str__(self):
        return f"{self.name} - {lengthToRuntime(self.length)}"

    def __repr__(self):
        return str(self)

class Bucket:
    def __init__(self, songs):
        self.songs = songs

    def getLength(self):
        final = 0
        for i in self.songs:
            final += i.length

        return final

    def addSong(self, song):
        self.songs.append(song)

    def __str__(self):
        return f"Bucket with length {lengthToRuntime(self.getLength())}: {self.songs}\n"

    def __repr__(self):
        return str(self)

def runtimeToLength(runtime):
    minutes, seconds = runtime.split(":", 1) # split runtime... 

    return int(minutes)*60 + int(seconds) # and turn it into a length in seconds

def lengthToRuntime(length):
    seconds = length%60
    minutes = round((length-seconds)/60) # round is needed to avoid 1.0:30 etc.

    return f"{minutes}:{seconds:02d}" # intentionally leaves hours as minutes (i.e. 60:09). 02d gives ":09" instead of ":9"


def splitSongList(list):
    firstSplit = [line.strip() for line in list.splitlines() if line.strip()] # if there is a line to split, split it, then add to array
    
    final = []
    for i in firstSplit:
        name, runtime = i.split(" - ", 1) # get name and runtime, then... 
        final.append(Song(name.strip(), runtimeToLength(runtime))) # ... use algorithm from above to fill the song

    return final

def greedyFill(songs, buckets):
    final = [Bucket([]) for _ in range(buckets)]
    sortedSongs = sorted(songs, key=lambda obj: obj.length, reverse=True)
    for i in sortedSongs:
        selection = min(final, key=lambda bucket: bucket.getLength())
        selection.addSong(i)

    return final


def main(songlist):
    formattedList = splitSongList(songlist)

    totalLength = 0
    for i in formattedList:
        totalLength += i.length

    sides = math.ceil(totalLength/SIDE_LENGTH)
    optimalSideLength = totalLength/sides

    greedy = greedyFill(formattedList, sides)

    print(greedy)
        

if __name__ == "__main__":
    main(songlist)