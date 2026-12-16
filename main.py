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
    symbols = []
    
    # separate the string at every comma
    for part in text.split(","):
        symbols.append(part.strip())    # strip extra whitespace and store it to symbols list
    
    return symbols


def read_arguments():
    # TODO: take sys.argv[1:], remove "--show" if present, return (args, show)
    pass


def read_file(path):
    # Split the file into settings (key: value) and rule lines.
    
    settings = {}       # configuration field list (Q, Σ, Γ, q0, B, F, tracks, and optional markers)
    rules = []          # list of raw transition functions
    
    # open the test file to get the rules
    with open(path, encoding="utf-8") as file:
        
        # parsing through the file, line by line
        for line in file:
            
            line = line.strip()         # remove whitespaces and line breaks
            
            # ignore blank lines and comments
            if line == "" or line.startswith("#"):
                continue
            
            # detect transition functions, save the line in rules
            if line.startswith("δ("):
                rules.append(line)
                
            # detect key-value pair
            elif ":" in line:
                key, value = line.split(":", 1)                     # split first color only
                settings[key.strip().lower()] = value.strip()
                
            # reject is neither a setting or transition function
            else:
                raise ValueError("Cannot understand line: " + line)
    
    # check all required TM definition field present
    for key in REQUIRED:
        
        # fail if any required component is missing
        if key not in settings:
            raise ValueError("The file is missing: " + key)
        
    # return the parsed settings dict and list of transition lines
    return settings, rules
    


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