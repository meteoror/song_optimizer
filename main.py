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

class Song:
    def __init__(self, name, length):
        self.name = name
        self.length = length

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

def main(songlist):
    formattedList = splitSongList(songlist)

    totalLength = 0
    for i in formattedList:
        totalLength += i.length

    print(totalLength)

if __name__ == "__main__":
    main(songlist)