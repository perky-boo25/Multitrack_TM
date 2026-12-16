"""main.py

Runs ANY multitrack machine described in a .txt file.
Give one string per track (tracks you leave out start blank).
"""
import sys

from multitrack_tm import MultiTrackTM, State

REQUIRED = ["states", "input symbols", "tape symbols", "blank", "tracks",
            "start state", "final states"]


def split_symbols(text):
    # '0, 1, +'  ->  ['0', '1', '+']
    # TODO: split on commas and strip spaces
    pass


def read_arguments():
    # TODO: take sys.argv[1:], remove "--show" if present, return (args, show)
    pass


def read_file(path):
    # Split the file into settings (key: value) and rule lines.
    # TODO: skip blank and '#' lines, put 'δ(' lines in rules, put 'key: value' lines
    #       in settings (lowercase key), raise ValueError for anything else or a missing
    #       REQUIRED key, return (settings, rules)
    pass


def split_rule(line):
    # TODO: break 'δ(q0, [0,0,B]) = (q1, [0,0,B], SR)' into
    #       (state_name, read, next_name, write, move); raise ValueError if it can't be read
    pass


def add_rule(states, line):
    # 'δ(q0, [0,0,B]) = (q1, [0,0,B], SR)' becomes one entry in q0's row.
    # TODO: split the rule, check both state names exist in states, call setNext
    pass


def optional_cell(settings, key):
    # TODO: return None if key is not in settings, otherwise a tuple of its symbols
    pass


def build_machine(path):
    # TODO: read the file, make a State for each name, add every rule,
    #       and return a MultiTrackTM built from the settings
    pass


def load_machine(path):
    # TODO: return build_machine(path), or print "Cannot load machine: ..." and return None
    #       on OSError or ValueError
    pass


def ask_for_tracks(machine):
    # TODO: ask for the track strings separated by spaces and return them as a list
    pass


def print_tracks(machine):
    # TODO: print "Track 1: ...", "Track 2: ..." from machine.get_tracks()
    pass


def run_machine(machine, tracks, show):
    # TODO: run machine.deltaHat(" ".join(tracks), show); on ValueError print
    #       "REJECTED: ..." and return 1; otherwise print ACCEPTED or REJECTED,
    #       print the tracks, and return 0 (accepted) or 1
    pass


def main():
    # TODO: read arguments, show usage and return 2 if there is no file, load the machine
    #       (return 2 if None), ask for tracks if none were given, then run the machine
    pass


if __name__ == "__main__":
    sys.exit(main())