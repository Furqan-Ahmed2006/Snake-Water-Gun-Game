# 🎮 Snake Water Gun Game

A fun variation of Rock-Paper-Scissors game with a unique South Asian twist! Play Snake Water Gun against the computer.

## 🎯 Game Overview

Snake Water Gun is a popular hand game, especially in South Asia:
- **Snake** drinks Water
- **Water** swallows Gun (rusts it)
- **Gun** shoots Snake
- Same choice = Tie

Challenge the computer and prove your gaming skills!

## ✨ Features

### Core Gameplay
- **Interactive Play** - Player vs Computer
- **Smart Computer AI** - Intelligent opponent
- **Score Management** - Track wins, losses, ties
- **Multiple Rounds** - Play best of series
- **Performance Stats** - View detailed statistics

### Game Modes
- **Single Game** - One round at a time
- **Series** - Play multiple rounds
- **Custom Rules** - Configurable game settings
- **Difficulty Levels** - Easy, Medium, Hard

### Statistics
- Win/Loss/Tie tracking
- Win percentage calculation
- Streak monitoring
- Game history

## 📦 Technologies Used

- **Python 3.x** - Core language
- **Random Module** - AI choices
- **Collections** - Statistics tracking
- **Tkinter** (Optional) - GUI version

## 📁 Project Structure

```
Snake-Water-Gun-Game/
├── game.py                    # Main game logic
├── gui_game.py               # GUI version (optional)
├── ai.py                     # AI opponent logic
├── config.py                 # Game configuration
├── test_game.py              # Unit tests
├── requirements.txt          # Dependencies
└── README.md                 # Documentation
```

## 🚀 Getting Started

### Prerequisites

```
Python 3.6+
```

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/Furqan-Ahmed2006/Snake-Water-Gun-Game.git
cd Snake-Water-Gun-Game
```

2. **Run the game**
```bash
python game.py
```

### GUI Version (if available)

```bash
python gui_game.py
```

## 🎮 How to Play

### Command Line Version

```
Welcome to Snake Water Gun!

Round 1
Your choice (snake/water/gun): snake
You chose: Snake 🐍
Computer chose: Water 💧
Snake drinks water... You win! 🎉

Score: You 1 - Computer 0

Round 2
Your choice (snake/water/gun): water
You chose: Water 💧
Computer chose: Gun 🔫
Water swallows gun... You win! 🎉

Score: You 2 - Computer 0

Continue playing? (yes/no): no

Final Results:
┌─────────────────────┐
│   GAME STATISTICS   │
├─────────────────────┤
│ Total Games: 2      │
│ Your Wins: 2        │
│ Computer Wins: 0    │
│ Ties: 0             │
│ Win Rate: 100%      │
└─────────────────────┘

You're the champion! 🏆
```

## 🎯 Game Rules

### Winning Logic

| Your Choice | Beats | Loses To |
|------------|-------|----------|
| Snake 🐍 | Water | Gun |
| Water 💧 | Gun | Snake |
| Gun 🔫 | Snake | Water |

### Game Outcomes
- **Win** - Your choice beats computer's choice
- **Loss** - Computer's choice beats yours
- **Tie** - Same choice by both players

## ⚙️ Configuration

Edit `config.py`:

```python
CHOICES = {
    'snake': '🐍',
    'water': '💧',
    'gun': '🔫'
}

# Win logic: key beats value
WINNING_LOGIC = {
    'snake': 'water',      # Snake drinks water
    'water': 'gun',        # Water swallows gun
    'gun': 'snake'         # Gun shoots snake
}

DIFFICULTY = 'medium'
```

## 🎯 Difficulty Levels

### Easy Mode
- Computer plays completely random
- No strategy or pattern recognition
- Fair chance for player to win
- Best for learning

### Medium Mode
- Computer plays mostly random
- Occasional strategic responses
- Balanced gameplay
- Recommended for most players

### Hard Mode
- Computer analyzes player patterns
- Tries to predict next move
- Uses adaptive strategy
- Challenge for experienced players

## 📊 Scoring System

### Points Earned
- **Win** = 1 point
- **Loss** = 0 points
- **Tie** = 0 points (some variants give 0.5)

### Winning Series
- Best of 3: First to 2 wins
- Best of 5: First to 3 wins
- Best of 7: First to 4 wins
- Custom: User-defined

## 💡 Game Strategies

### For Players

1. **True Random** - Genuinely random choices
2. **Pattern Mixing** - Avoid repeating same choice
3. **Observation** - Watch for computer patterns
4. **Probability** - Use statistics in your favor

### Computer AI Strategies

1. **Random** - Uniform random selection
2. **Counter** - Try to beat last player choice
3. **Pattern Detection** - Learn from patterns
4. **Adaptive** - Change strategy based on performance

## 📈 Gameplay Statistics

The game tracks:
- Games played
- Wins, losses, ties
- Win percentage
- Streaks (current & best)
- Average game duration
- Choice frequency

## 🧪 Testing

### Run Tests

```bash
pytest test_game.py -v
```

### Test Scenarios

- Correct win determination
- Score calculation accuracy
- AI behavior validation
- Input validation
- Game flow logic

## 🎨 Customization Options

### Change Emojis

```python
CHOICES = {
    'snake': '🐍',
    'water': '🌊',  # Change water emoji
    'gun': '🔫'
}
```

### Add More Choices

Extend the game with additional options:
```python
CHOICES = ['snake', 'water', 'gun', 'stone', 'fire']
```

### Custom Messages

Personalize game messages and responses

## 📦 Dependencies

**Minimal!** No external dependencies for CLI version.

Optional for GUI/Advanced:
```
pytest>=6.0.0
pygame>=2.0.0  # For sound effects
```

## 🚀 Future Enhancements

- [ ] Leaderboard system
- [ ] User accounts and profiles
- [ ] Multiplayer online mode
- [ ] Sound effects and music
- [ ] Animated GUI version
- [ ] Tournament bracket system
- [ ] Achievement badges
- [ ] Mobile app version
- [ ] Extended rule variants
- [ ] AI difficulty progression

## 🐛 Troubleshooting

### "Invalid choice" error
- Use lowercase: 'snake', 'water', 'gun'
- Check spelling carefully
- No extra spaces

### Score not updating
- Verify game logic
- Check variable initialization
- Review game flow

### Computer always wins
- This might happen on Hard difficulty
- Try Easy mode to learn
- Review strategies section

## 🎓 Learning Outcomes

This project teaches:
- Game logic implementation
- Random choice generation
- Score tracking and statistics
- AI/Computer opponent logic
- User input validation
- Control flow and loops
- Data structure usage
- Unit testing

## 🤝 Contributing

Contributions welcome! Consider:
- Better AI algorithms
- GUI improvements
- New game variants
- Performance optimization
- Bug fixes
- Documentation improvements

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💼 Author

**Furqan Ahmed**
- GitHub: [@Furqan-Ahmed2006](https://github.com/Furqan-Ahmed2006)
- LinkedIn: [Furqan Ahmed](https://www.linkedin.com/in/furqanahmedcs)

## 🎮 Related Games

- Rock Paper Scissors Game
- Number Guessing Game
- Tic Tac Toe Game

---

**Last Updated**: June 2026  
**Status**: Active & Maintained ✅
