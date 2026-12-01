# Snake Game

A Snake game with obstacles, built with Python's built-in turtle module.

## How to play
- Move the snake with **W** (up), **A** (left), **S** (down) and **D** (right).
- Eat the red food to grow and earn 10 points.
- Avoid the orange blocks, the walls and your own body. Hitting any of them restarts the game.
- Every time you eat food, the orange blocks jump to new random positions.
- The game speeds up slightly with each food eaten.
- Your high score is shown at the top of the screen (it resets when you close the game).

## Requirements
- Python 3
- No extra installs needed (turtle, time and random come with Python)

## How to run
1. Save the code as `snake.py`
2. Open a terminal in that folder
3. Run: `python snake.py`
4. Click on the game window and press W, A, S or D to start

## Features
- Keyboard controls (the snake can't reverse into itself)
- Random food placement on a grid
- Growing snake body that follows the head
- 7 random obstacle blocks that move whenever food is eaten
- Score and high score display
- Game restarts on hitting a wall, a block or the snake's own body

## Customization
- Change `num_block` at the top of the code to add or remove obstacles.
- Change `delay` to set the starting speed (smaller is faster).

## Author
Paarvathi Nanda S
