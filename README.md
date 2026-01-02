# Word Game

This project is a word game that allows users to input 7 letters and find the longest word that can be formed from those letters using a provided dictionary.

## Project Structure

```
word-game
├── src
│   ├── main.py          # Entry point of the application
│   ├── game.py          # Contains the Game class for game logic
│   ├── word_finder.py   # Function to find the longest word from letters
│   └── utils
│       └── __init__.py  # Utility functions
├── data
│   └── dictionary.txt    # List of valid words
├── tests
│   ├── __init__.py       # Test suite initialization
│   ├── test_game.py      # Unit tests for the Game class
│   └── test_word_finder.py # Unit tests for the word finder function
├── requirements.txt       # Project dependencies
└── README.md              # Project documentation
```

## How to Run the Game

1. Clone the repository to your local machine.
2. Navigate to the project directory.
3. Install the required dependencies using:
   ```
   pip install -r requirements.txt
   ```
4. Run the game using:
   ```
   python src/main.py
   ```

## Contributing

Feel free to submit issues or pull requests for improvements or bug fixes.