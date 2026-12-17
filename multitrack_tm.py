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
       
    def delta(self, read):
        # Return (next_state, write, move), or None if there is no rule.
        
        return self.next.get(tuple(read))           # get gives None when the key is missing 


# =====================================================================
class MultiTrackTM:
    def __init__(self, q, f, sigma, tape_symbols, num_tracks, start,
                 blank="B", left_end=None, right_end=None):
        
        self.q = deepcopy(q)
        self.f = list(f)
        self.sigma = list(sigma)
        self.tape_symbols = list(tape_symbols)
        self.num_tracks = num_tracks
        self.blank = blank
        self.left_end = left_end
        self.right_end = right_end
        self.start = self.get_state(start)
        self.tapeHead = self.start
        self.tape = []    
        self.head = 0     
        self.steps = 0
        self.last_move = None
        self.check()

    def get_state(self, name):
        for state in self.q:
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
                raise ValueError("State " + state.name + ": " + str(write) + " is not a tape symbol")

    # ------------------------------------------------------------------
    # Input string(s) -> tape
    # ------------------------------------------------------------------
    def check_input(self, tracks):
        # TODO: reject too many tracks, empty input, or any symbol not in self.sigma
        pass

    def make_columns(self, tracks):
        # ['011', '001'] -> [('0','0','B'), ('1','0','B'), ('1','1','B')]
        # TODO: pad missing tracks with "", pad short tracks with blanks, group by column
        pass

    def load_input(self, tracks):
        # Tape = [padding/left end] + input columns + [padding/right end]. Head on first input column.
        # TODO: check input, build columns, add blank padding (or end cells), set self.tape and self.head
        pass

    # ------------------------------------------------------------------
    # Tape operations
    # ------------------------------------------------------------------
    def move_head(self, move):
        # TODO: shift self.head for R/SR/L/SL, then add a blank cell if the head went past either end
        pass

    def tape_text(self):
        # TODO: build one "Track n:" row per track and a '^' line under the head
        pass

    # ------------------------------------------------------------------
    # Running the machine
    # ------------------------------------------------------------------
    def step(self):
        # Do ONE move. Return False when there is no rule (the machine halts).
        # TODO: read the cell, look up delta, save self.last_move, write, move_head, update tapeHead
        pass

    def deltaHat(self, string, show=False, max_steps=100000):
        # Run on the input, with tracks separated by spaces, e.g. "011 001".
        # Return True if the machine halts in a final state.
        # TODO: load input, reset tapeHead/steps/last_move, loop step() up to max_steps,
        #       print each step if show, raise ValueError if it never halts,
        #       return whether the halting state is in self.f
        pass

    def show(self, title):
        # TODO: print the title with the current state, then the tape
        pass

    # ------------------------------------------------------------------
    # Result
    # ------------------------------------------------------------------
    def get_tracks(self):
        # Final content of each track as a string (end cells and outer blanks removed).
        # TODO: drop the end cells if present, join symbols per track, strip blanks
        pass