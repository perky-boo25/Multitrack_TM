# multitrack_tm.py
#
# Two classes: State and MultiTrackTM.
# Nothing here is specific to one problem. The states and rules are set up
# outside these classes (see main.py).
# The machine only looks up a rule, writes, moves, and changes state.

from copy import deepcopy

MOVES = ["R", "SR", "L", "SL", "S"]


# =====================================================================
class State:
    # One state and its row of the transition table.

    def __init__(self, name):
        self.name = name                                # state name: "q0" or "qf"
        self.next = {}                                  # transition functions: { read tuple: (next_state, write tuple, move)}


    def setNext(self, read, next_state, write, move):  
        
        # Add transition function : reading these symbols -> go to next_state, write move
        read = tuple(read)
        write = tuple(write)
       
        # reject a move/direction not in MOVES
        if move not in MOVES :
            raise ValueError("Move not Valid:" + move)
       
        # if this state already has a rule for these symbols
        if read in self.next:
           raise ValueError(f"Duplicate rule: δ({self.name}, [{', '.join(read)}]) is already defined")

        self.next[read] = (next_state, write, move)
       
    def delta(self, read):
        # Return (next_state, write, move), or None if there is no rule.
        
        return self.next.get(tuple(read))           # get gives None when the key is missing 


# =====================================================================
class MultiTrackTM:
    def __init__(self, q, f, sigma, tape_symbols, num_tracks, start,
                 blank="B", left_end=None, right_end=None):
        
        # deepcopy q to avoid accidental changes to the original states
        self.q = deepcopy(q)                       # list of State objects

        # shallow copy since strings are immutable - nothing to protect 
        self.f = list(f)                             # list of final states
        self.sigma = list(sigma)                     # input symbols
        self.tape_symbols = list(tape_symbols)       # tape symbols (includes sigma + blank)

        self.num_tracks = num_tracks                 # number of tracks
        self.blank = blank                           # blank symbol
        self.left_end = left_end                     # left end cell symbol
        self.right_end = right_end                   # right end cell symbol

        self.start = self.get_state(start)           # starting state (looksup to q0)
        self.tapeHead = self.start                   # current state during run

        # runtime variables 
        self.tape = []                               # list of cells (tuples of symbols)
        self.head = 0                                # index of the read/write head
        self.steps = 0                               # how many moves have been made
        self.last_move = None                        # record of most recent transition

        self.check()

    
    def get_state(self, name):
        # searches self.q (deepcopy)
        for state in self.q:

            # return the state object if matching name is found
            if state.name == name:
                return state
        raise ValueError("Unknown state: " + name)
        

    # ------------------------------------------------------------------
    # Checking the machine definition
    # ------------------------------------------------------------------
    def check(self):
    
        # check if every final states is a valid state
        for name in self.f:
            self.get_state(name)
            
        # check both ends if it matches num_tracks
        self.check_end_cell(self.left_end)
        self.check_end_cell(self.right_end)
        
        # check every transition rule defined across all states
        for state in self.q:
            self.check_state(state)
        

    def check_end_cell(self, cell):
        
        # nothing to validate if end marker is not used
        if cell is None:
            return
        
        # each boundary cell must have one symbol per track
        if len(cell) != self.num_tracks:
            raise ValueError("End cell " + str(cell) + " needs one symbol per track")
        

    def check_state(self, state):
        
        # check every transition δ(q, X) = (p, Y, D/SD) in this state
        for read, rule in state.next.items():           # items() - dict methos that returns all (read, rule) pairs
            write = rule[1]                             # extract replacement tape symbols Y                    
            self.check_rule(state, read, write)         # check both X and Y against num_tracks and tape_symbols

    def check_rule(self, state, read, write):
        # read and write need one symbol per track, and every symbol
        # must be in self.tape_symbols
        
        
        if len(read) != self.num_tracks:
            raise ValueError("State " + state.name + ": " + str(read) + " needs one symbol per track")
        
        if len(write) != self.num_tracks:
            raise ValueError("State " + state.name + ": " + str(write) + " needs one symbol per track")
        
        for symbol in read + write:
            if symbol not in self.tape_symbols:
                raise ValueError("State " + state.name + ": " + symbol + " is not a tape symbol")

    # ------------------------------------------------------------------
    # Input string(s) -> tape
    # ------------------------------------------------------------------

    # validates input strings before they are put on the tape
    # tracks - list of strings, one per track
    def check_input(self, tracks):

        # checks if we give more strings than the machine has tracks
        if len(tracks) > self.num_tracks: 
            raise ValueError("Too many tracks: the machine has " + str(self.num_tracks))

        # concatenate all the strings into one long string 
        text = "".join(tracks)

        # no input at all 
        if text == "":
            raise ValueError("Input is empty")

        # checks the symbols if they are belong to input alphabet
        for symbol in text: 
            if symbol not in self.sigma:
                raise ValueError("Symbol " + symbol + " is not in the input alphabet")
        

    def make_columns(self, tracks):
        # turns the list of track strings into columns
        # ['011', '001'] -> [('0','0','B'), ('1','0','B'), ('1','1','B')]
        tracks = list(tracks)

        # add empty strings until the count matches
        while len(tracks) < self.num_tracks:
            tracks.append("")

        # finds the longest track -> no. of columns
        length = max(len(track) for track in tracks)

        # adding blank until lengths are matched
        padded = []
        for track in tracks:
            padded.append(track.ljust(length, self.blank))

        # track string -> columns 
        columns = []
        for i in range(length):
            column = []

            for track in padded:
                # collects ith char for every track to the column list 
                column.append(track[i])

            # converts the list to a tuple and add it to columns list
            columns.append(tuple(column))

        return columns 

    def load_input(self, tracks):
        # Tape = [padding/left end] + input columns + [padding/right end]. Head on first input column.
        
        # validate input 
        self.check_input(tracks)

        # track strings -> list of column tuples
        columns = self.make_columns(tracks)

        # Case 1: no end markers (default)
        if self.left_end is None and self.right_end is None:

            # put 2 blanks cells for each side of the input
            pad = [(self.blank,) * self.num_tracks] * 2
            columns = pad + columns + pad

            # index of the first column
            head = 2

        # Case 2 : end markers supplied
        else: 
            head = 0
            if self.left_end is not None:
                # puts the left marker at the very start 
                columns.insert(0, self.left_end)

                # move the head to the first input column (next index)
                head = 1

            # just append the right marker after the input
            if self.right_end is not None:
                columns.append(self.right_end)

        # store finished tape and head position
        self.tape = columns
        self.head = head

    # ------------------------------------------------------------------
    # Tape operations
    # ------------------------------------------------------------------
    def move_head(self, move):
        # inc or dec head depending on the direction
        if move in ["R", "SR"]:
            self.head += 1
        if move in ["L", "SL"]:
            self.head -= 1

        # when the tape needs to grow, add a blank cell each track
        blank_cell = (self.blank,) * self.num_tracks
        if self.head < 0:
            self.tape.insert(0, blank_cell)
            self.head = 0                       # new blank cell is now at index 0

        # falling off the right end
        if self.head >= len(self.tape):
            self.tape.append(blank_cell)        # just append the blank cell
        

    def tape_text(self):
        # builds a text picture of the tape, one line per track
        lines = []
        for i in range(self.num_tracks):
            row = ""
            for cell in self.tape:
                # prints a symbol then two whitespaces
                row += cell[i] + "  "
            # to be printed by rows
            lines.append("  Track " + str(i + 1) + ":  " + row)

        # pointer ^ under the head's cell
        # "  Track " + str(i + 1) + ":  " is 12 characters long
        # 1 symbol + two spaces = 3 each symbol 
        lines.append(" " * (12 + 3 * self.head) + "^")

        # join all the lines with newline into one string -> to be printed
        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Running the machine
    # ------------------------------------------------------------------
    def step(self):
        # Do ONE move. Return False when there is no rule (the machine halts).
        
        # gets the cell under the head
        read = self.tape[self.head]

        # looks up read (cell under the head)
        # returns (next_state, write, move) tup;e
        rule = self.tapeHead.delta(read)

        # machine halts if there is no rule
        if rule is None:
            return False

        # unpacks the tuple into three variables
        next_state, write, move = rule

        # records what just happened using names (for display)
        # δ(p, [X1, X2, X3]) = (q, [Y1, Y2, Y3], SD)
        self.last_move = (self.tapeHead.name, read, write, move, next_state.name)

        # overwrites the current cell with new symbols
        self.tape[self.head] = write

        # then move the head depends on the direction
        self.move_head(move)

        # switches to the new state
        self.tapeHead = next_state

        return True

    def deltaHat(self, string, show=False, max_steps=100000):
        # Run on the input, with tracks separated by spaces, e.g. "011 001".
        # Return True if the machine halts in a final state.
        self.load_input(string.split())

        # reset the run state 
        self.tapeHead = self.start
        self.steps = 0
        self.last_move = None

        # with --show, prints the initial state name first
        if show:
            self.show("Start")

        # runs fewer than max_steps (100000 moves)
        # safety limit because TM can loop forever
        while self.steps < max_steps:   
            moved = self.step()             # does one transition, returns True or False
            if not moved:
                break                       # machine halted
            self.steps += 1                 # inc step counter

            # unpack the record step() saved and print the transition
            if show:
                old, read, write, move, new = self.last_move
                print(f"Step {self.steps}: δ({old}, {list(read)}) = ({new}, {list(write)}, {move})")
                print(self.tape_text())
                print()

        # to see if the loop ends because the step limit was reached
        if self.steps == max_steps and self.tapeHead.delta(self.tape[self.head]) is not None:
            raise ValueError("Did not halt within " + str(max_steps) + " steps")

        # the summary line (if halts normally)
        if show:
            print("Halted in " + self.tapeHead.name + " after " + str(self.steps) + " steps.")

        # TRUE if halted in final state, otherwise FALSE
        # TRUE -> accepted ; FALSE -> rejected
        return self.tapeHead.name in self.f


    def show(self, title):
        # print the title with the current state, then the tape
        print(title + ": state = " + self.tapeHead.name)
        print(self.tape_text())                 # prints what tape_text() builds
        print()

    # ------------------------------------------------------------------
    # Result
    # ------------------------------------------------------------------
    def get_tracks(self):
        # Final content of each track as a string (end cells and outer blanks removed).

        # copy the tape so that removing end marker won't damage the original
        cells = list(self.tape)

        # removing end markers 
        if self.left_end in cells:
            cells.remove(self.left_end)

        # anticipate wrong removal of right_end in the case
        # machine's rules had written a cell equal the right marker
        if self.right_end in cells:
            cells.reverse()
            cells.remove(self.right_end)
            cells.reverse()

        # rebuild each track as a string
        tracks = []
        for i in range(self.num_tracks):
            text = ""
            for cell in cells:
                # takes the symbol at ith position from each cell
                # combining them into one string
                text += cell[i]

            # removes blank symbols from both ends of the string
            tracks.append(text.strip(self.blank))
        # return the list of cleaned strings
        return tracks
