# Battle Bots – Python Text-Based Game

Battle Bots is a Python-based, text-driven battle simulator designed as an experimental project to explore object-oriented programming concepts, AI logic, and user interaction. The game allows players to pit their own custom Battle Bot against an AI-controlled opponent in a turn-based combat arena.

---

## Project Overview

In Battle Bots, each participant controls a Battle Bot with a set of attributes:

- **Health** – Determines the bot’s survivability  
- **Attack** – The bot’s offensive strength  
- **Defense (Armor)** – Reduces incoming damage  
- **Speed** – Determines action order each round  

The AI bot makes decisions based on a probabilistic strategy, while the user-controlled bot allows the player to choose actions interactively. Combat continues in rounds until one bot is defeated.

This project served as an experimental playground to explore multiple programming concepts in a single, cohesive application:

- **Object-Oriented Programming (OOP)** – Each bot is defined as a class with properties and methods, encapsulating behavior and state.  
- **Randomized AI Behavior** – The AI bot uses probability-driven actions to simulate decision-making.  
- **User Input Handling** – The game parses user commands and provides dynamic feedback.  
- **Turn-Based Logic** – Rounds and action order are determined based on bot attributes like speed.  
- **Basic Game Loop & State Management** – Continuous rounds until a victory condition is met.  

---

## Features

- Fully interactive text-based battle arena  
- AI bot with probabilistic decision-making  
- Player-controlled bot with multiple strategic actions  
- Dynamic, real-time combat stats and feedback  
- ASCII art for immersive, retro-style presentation  

---

## Installation & Usage

1. Clone the repository:

bash
git clone https://github.com/yourusername/battle-bots.git
cd battlebots
Run the game using Python 3:

bash
Copy code
python battlebots.py
Follow the on-screen prompts to:

Enter your bot’s name

Enter the AI bot’s name

Choose actions each round (attack, build attack, build armor, or build speed)

Learning & Experimentation
This project was designed as an experimentation platform for exploring programming concepts, including:

Creating and manipulating multiple Python classes

Encapsulation of attributes and behavior

Randomized AI decision-making

Interactive console input and output

Turn-based game mechanics and state tracking

It is a demonstration of how object-oriented principles can be combined with basic AI and user interaction to create a fun and dynamic game.

Optional Enhancements
Future versions could include:

Multiple AI difficulty levels

Expanded action sets and special abilities

Graphical interface with Pygame

Persistent player stats and battle history

License
This project is open for educational and experimental use. No warranty is provided.