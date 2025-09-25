# MENACE JSON Data Explanation

This project uses a JSON file to represent MENACE's (Matchbox Educable Noughts And Crosses Engine) learned strategy for playing Tic-Tac-Toe.

## Structure

- The JSON is a dictionary (object) where:
  - **Keys** are board states (as strings).
  - **Values** are dictionaries mapping move positions (0–8) to probabilities.

## Board State Key

- Each key is a string of 9 characters, e.g. `"xox------"`.
  - Each character represents a cell in the Tic-Tac-Toe board:
    - `'x'` = X played here
    - `'o'` = O played here
    - `'-'` = empty cell
  - The order is left-to-right, top-to-bottom (positions 0–8).

## Move Probabilities

- Each value is a dictionary:
  - **Keys**: numbers 0–8 (board positions)
  - **Values**: probability (or weight) of choosing that move in this state

Example:
```json
"xox------": {
  "0": 0,      // can't play here (already filled)
  "1": 0,      // can't play here
  "2": 0,      // can't play here
  "3": 0.311,  // probability to play at position 3
  "4": 0.131,  // probability to play at position 4
  ...
}
```
## How Menace selects a move
Angenommen freie Felder sind [1, 4, 8] mit Gewichten:

1: 2, 4: 5, 8: 3 → total = 10

Abschnitte auf der Linie [0,10]:

Feld 1: [0, 2)

Feld 4: [2, 7) (weil 2 + 5 = 7)

Feld 8: [7, 10)

Jetzt wird r zufällig in [0,10] gezogen:

Wenn r = 1.4 → liegt in [0,2) → Feld 1

Wenn r = 3.2 → liegt in [2,7) → Feld 4

Wenn r = 9.1 → liegt in [7,10) → Feld 8

Wahrscheinlichkeiten (ohne je zu „normieren“):

P(Feld 1) = 2/10 = 20%

P(Feld 4) = 5/10 = 50%

P(Feld 8) = 3/10 = 30%

---

## How to Read It

- For a given board state, MENACE uses these numbers to decide which move to make next.
- Higher numbers mean MENACE is more likely to pick that move.
- Zeros mean that move is not possible (already occupied).

---

## My findings
- 1. Do not save 10 string literals lol
- 2. Train the machine with random moves first to save time, which is basically a machine to, just very dumb. How is that called?
- 3. Fine tuning with human opponents
- 4. For certain board states you could already predefine the strategy, rather than start from scratch, altough i am not sure if that makes sense it any sense, because you can just train it with random moves? So is it worth your time?
- 5. You can iterate through a list of integers. in general for any list. did not know that.
- 6. Draw is better than a loos
- 7. I was not sure how to the reward/punishment ratio had to me so i asked chatgpt for help. It shapes menace's "personality". Examples: 1:1 even balance, 3:1 explores aggressive strategies, 1:3 plays the safe game because of hard punishment.
- 8. 0 is the bottom limit, no negative values allowed. max method
- 9. Json index are strings, not ints which i needed to take care of.
- 10. How to test, if its correct?
- 11. Training with random moves did an amazing job.

---

**Summary:**  
This JSON is MENACE’s learned strategy: for each possible board state, it stores how likely it is to pick each possible move.