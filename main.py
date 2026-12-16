# main.py
#
# Runs any multitrack machine defined in a .txt file.
# Pass one string per track (omitted tracks start blank).
#
#     python main.py test.txt 011 001          track 1 = 011, track 2 = 001
#     python main.py test.txt 011 001 --show   print every step
#     python main.py test.txt                  prompt for track inputs
import sys

from multitrack_tm import MultiTrackTM


def read_arguments():
    # TODO: grab CLI args from sys.argv[1:] and check whether "--show" was passed
    pass


def load_machine(path):
    # TODO: create and return a MultiTrackTM(path), or print the error and return None if loading fails
    pass


def ask_for_tracks(machine):
    # TODO: ask the user to type the track strings separated by spaces
    pass


def print_tracks(machine):
    # TODO: display the final content of each track ("Track 1: ...", "Track 2: ...", etc.)
    pass


def run_machine(machine, tracks, show):
    # TODO: run deltaHat(), print ACCEPTED or REJECTED along with the final tracks, and return 0 or 1
    pass


def main():
    # TODO: read args, load the machine file, get the track inputs, and run the machine
    pass


if __name__ == "__main__":
    sys.exit(main())
