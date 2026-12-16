# KAL Online Database Tool

**Video Demo:** \[YouTube video link\]](https://youtu.be/xlo3l96sLeU)

## Description

The KAL Online Database Tool is a Python console application that allows users to retrieve and modify selected player information stored in a Microsoft SQL Server database.

The idea for this project comes from my personal history with KAL Online, a Korean MMORPG. Between 2010 and 2015, I was a server administrator for a private KAL Online server. Before that, I had played the game for approximately two years.

During my time as a server administrator, I became interested in the technical side of the game, especially database administration and the tools used to manage player information. A former colleague, who had a background in PHP development, created database scripts that allowed us to query and modify database entries through a web browser. I found this fascinating and became interested in learning programming myself.

At the time, I experimented with several programming languages, including PHP, C, C++, and C#. However, due to work and family commitments, I never pursued it further.

Several years later, I decided to teach myself programming and started Harvard's CS50P course. With this final project, I wanted to revisit that original interest and build a small database administration tool of my own.

## Features

The application currently provides the following functionality:

- Connects to a Microsoft SQL Server database.
- Supports both SQL Server Authentication and Windows Authentication.
- Reads database connection settings from an external `config.ini` file.
- Searches for a player by character name.
- Displays selected player information, including PID, admin status, character name and level.
- Allows selected player attributes to be modified:
  - Admin Status
  - Character Name
  - Level

The displayed and editable values are examples taken from a real KAL Online database. The actual database contains many additional player attributes, such as guild information and character statistics.

For example, the admin status determines a player's permissions within the game. A status of 0 represents a regular player, 8 represents a Game Master, and 11 represents an administrator.

## Design Decisions

I decided to build this application as a console program rather than a graphical user interface.

The main goal was to focus on Python, database connectivity, SQL queries, and the overall program structure.

The application uses a main menu to guide the user through the available functions. Database connection settings are separated from the application code using `config.ini`. I also implemented two different connection methods to support different authentication options.

The program uses `pyodbc` to communicate with Microsoft SQL Server. SQL parameters are used when querying and updating player information.

I have experimented with PySide6 and graphical user interfaces in my own time. Exploring GUI development is something I would like to continue in the future. For this project, however, I deliberately kept the application as a console-based tool.

## Project Files

- `project.py` – Main application containing the menu, database connection handling, player searches, and update functionality.
- `test_project.py` – Tests for selected application functions using pytest and mocked database connections.
- `config.ini` – External configuration file containing the database connection settings.
- `requirements.txt` – Lists the external Python packages required by the application.

## Requirements

- Python
- Microsoft SQL Server
- `pyodbc`

Install the required Python package with:


pip install -r requirements.txt


The database connection settings must be configured in `config.ini` before running the application.

## Testing

The project includes automated tests written with pytest. The tests cover selected functions, including character name input, player update input, and database update handling.

Mock objects are used to test database-related functionality without requiring an active database connection during testing.