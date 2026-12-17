# Multitrack_TM

### Authors
- Justin B. Lauricio
- Percie Louise Y. Samaniego

## What is a Multitrack Turing Machine?

A **Multitrack Turing Machine** is a variant of a standard Turing Machine whose single tape is divided into $k$ parallel tracks. Instead of reading and writing one symbol per cell, a single read/write head operates on an entire column of $k$ symbols $[X_1, X_2, \dots, X_k]$ at once.

Each transition follows the form:

$$\delta(q, [X_1, \dots, X_k]) = (p, [Y_1, \dots, Y_k], D)$$

where:
- $q$ is the current state and $p$ is the next state
- $[X_1, \dots, X_k]$ are the symbols read across all $k$ tracks
- $[Y_1, \dots, Y_k]$ are the symbols written back to the cell
- $D \in \{\texttt{R}, \texttt{SR}, \texttt{L}, \texttt{SL}, \texttt{S}\}$ is the head movement (Right, Shift Right, Left, Shift Left, or Stay)

### Project Files

| File | Description |
| --- | --- |
| `multitrack_tm.py` | Generic `State` and `MultiTrackTM` simulator classes (validation, tape management, execution, and tracing). |
| `main.py` | CLI runner that loads any multitrack TM definition from a `.txt` file and runs it on track inputs. |
| `machine/test.txt` | Sample 3-track Turing Machine for *n*-bit binary addition. |

## Examples

The included `machine/test.txt` defines a **3-track *n*-bit binary adder**:
- **Track 1:** Operand A (binary string)
- **Track 2:** Operand B (binary string of the same bit length)
- **Track 3:** Sum (starts blank `B`)

### 1. Basic addition (`011 + 001 = 100`)
```bash
python main.py machine/test.txt 011 001
```
Output:
```text
ACCEPTED
Track 1: 011
Track 2: 001
Track 3: 100
```

### 2. With `--show` (step-by-step tape trace)
```bash
python main.py machine/test.txt 011 001 --show
```
Output:
```text
Start: state = q0
  Track 1:  B  0  1  1  +
  Track 2:  +  0  0  1  =
  Track 3:  =  B  B  B  B
               ^

Step 1: δ(q0, ['0', '0', 'B']) = (q0, ['0', '0', 'B'], SR)
  Track 1:  B  0  1  1  +
  Track 2:  +  0  0  1  =
  Track 3:  =  B  B  B  B
                  ^

...

Step 8: δ(q1, ['B', '+', '=']) = (qf, ['B', '+', '='], SR)
  Track 1:  B  0  1  1  +
  Track 2:  +  0  0  1  =
  Track 3:  =  1  0  0  B
               ^

Halted in qf after 8 steps.
ACCEPTED
Track 1: 011
Track 2: 001
Track 3: 100
```

## How to run this?

### Requirements
- Python 3 (standard library only; no external packages required)

### Command-Line Usage
```bash
# Run with track inputs (omitted tracks start blank)
python main.py <machine.txt> <track1> [track2 ...]

# Run with step-by-step tape trace
python main.py <machine.txt> <track1> [track2 ...] --show

# Interactive mode (prompts for track strings)
python main.py <machine.txt>
```

### Machine Definition File Format (`.txt`)
Any custom multitrack Turing Machine can be defined in a `.txt` file using `#` for comments, `key: value` settings, and `δ(...)` transition lines:

```text
states: q0, q1, qf
input symbols: 0, 1
tape symbols: 0, 1, B
blank: B
tracks: 3
start state: q0
final states: qf

# Optional boundary markers (one symbol per track)
# left end: B, +, =
# right end: +, =, B

δ(q0, [0, 0, B]) = (q1, [0, 0, 0], SR)
```

#### Required fields
- `states`
- `input symbols`
- `tape symbols`
- `blank`
- `tracks`
- `start state`
- `final states`

#### Optional fields
- `left end`
- `right end`

#### Valid moves
- `R` — Right
- `SR` — Shift Right
- `L` — Left
- `SL` — Shift Left
- `S` — Stay
