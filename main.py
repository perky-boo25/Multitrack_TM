"""main.py

Runs ANY multitrack machine described in a .txt file.
Give one string per track (tracks you leave out start blank).

    python main.py machine/test.txt 011 001          track 1 = 011, track 2 = 001
    python main.py machine/test.txt 011 001 --show   also print every step
    python main.py machine/test.txt                  asks for the track strings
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
    # parse CLI arguments to positional values
    
    args = sys.argv[1:]                 # do not scan 0th index
    show = False                        
    
    # check if user requested a trace of every TM move
    if "--show" in args:
        show = True                     # turn on move-by-move tape tracing
        args.remove("--show")           # remove file path and input strings remain
    
    return args, show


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
    
    # split all spaces, for splitting consistency
    short = line.replace(" ", "")
    
    # δ(q, [X1,...,Xk]) = (p, [Y1,...,Yk], D/SD)
    try:
        left, right = short.split("])=(")               # split transition input from output
        state_name, read = left[2:].split(",[")         # get current state and what to machine should read
        next_name, rest = right.split(",[")             # get new/resulting state, and remaining write/direction part
        write, move = rest.split("],")                  # separate replacement tape symbols from direction D/SD
    
    # error if does not follow format δ(q, [...]) = (p, [...], D) 
    except ValueError:
        raise ValueError("Cannot read this rule: " + line)
    
    # remove the closing parenthesis from the direction token
    move = move.replace(")", "")
    
    # return (q, X, p, Y, D) as raw strings
    return state_name, read, next_name, write, move
    


def add_rule(states, line):
    # 'δ(q0, [0,0,B]) = (q1, [0,0,B], SR)' becomes one entry in q0's row.
    
    # unpack current state, read, new state, write, direction
    state_name, read, next_name, write, move = split_rule(line)
    
    # the states p and q should belong to set of states Q
    for name in [state_name, next_name]:
        if name not in states:
            raise ValueError("Unknown state: " + name)
        
    # register δ(q, X) = (p, Y, D) on state q
    states[state_name].setNext(split_symbols(read), states[next_name], split_symbols(write), move)


def optional_cell(settings, key):
    
    # return none when its optional end-marker is not specified
    if key not in settings:
        return None
    
    # convert the end-marker symbols into a tuple (one symbol per track)
    return tuple(split_symbols(settings[key]))


def build_machine(path):
    
    settings, rules = read_file(path)       # parse file into settings and transition rules
    states = {}                             # State object for every state in Q
    
    # make a State object for every state in Q
    for name in split_symbols(settings["states"]):
        states[name] = State(name)
      
    # attach every transition function rule δ to its corresponding state
    for line in rules:
        add_rule(states, line)
    
    # machine building
    return MultiTrackTM(
        list(states.values()),                          # Q
        split_symbols(settings["final states"]),        # F
        split_symbols(settings["input symbols"]),       # Σ
        split_symbols(settings["tape symbols"]),        # Γ
        int(settings["tracks"]),                        # k
        settings["start state"],                        # q0
        settings["blank"],                              # B
        optional_cell(settings, "left end"),            # boundary M_L
        optional_cell(settings, "right end")            # boundary M_R
    )


def load_machine(path):
    
    try:
        return build_machine(path)                      # load and validate TM
    
    
    except (OSError, ValueError) as error:              # handles error
        print("Cannot load machine: " + str(error))
        return None


def ask_for_tracks(machine):
    
    # ask for track inputs
    prompt = "Input strings for " + str(machine.num_tracks) + " tracks, separated by spaces: "
    text = input(prompt)
    
    # split the line into one input string per provided track
    return text.split()


def print_tracks(machine):
    
    tracks = machine.get_tracks()
    
    # prints each track numbers
    for i in range(len(tracks)):
        print("Track " + str(i + 1) + ": " + tracks[i])


def run_machine(machine, tracks, show):
    
    try:
        accepted = machine.deltaHat(" ".join(tracks), show)
    except ValueError as error:
        print("REJECTED: " + str(error))
        return 1
    
    # checks whether TM halted in a final state
    if accepted:
        print("ACCEPTED")
    else:
        print("REJECTED")
    
    # prints the resulting contents of every track on the tape
    print_tracks(machine)
    
    # return exit code 0 if accepted, 1 if rejected
    if accepted:
        return 0
    
    return 1


def main():
    # parse CLI arguments
    args, show = read_arguments()
    
    # require at least the machine definition file path
    if len(args) == 0:
        print("Usage: python main.py machine.txt track1 track2 ... [--show]")
        return 2
    
    # construct the machine
    machine = load_machine(args[0])
    
    # stop if the machine could not be loaded
    if machine is None:
        return 2
    
    tracks = args[1:]
    
    # if none were given, prompt the user interactively
    if len(tracks) == 0:
        tracks = ask_for_tracks(machine)

    # execute the TM and return its exit code
    return run_machine(machine, tracks, show)

if __name__ == "__main__":
    sys.exit(main())