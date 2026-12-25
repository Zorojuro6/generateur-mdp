[Français](README.fr.md) | English

# Password Generator

Generates passwords according to a specific set of rules. Written in Python.

## Features

- Generates a random password using the `secrets` module, which is designed for security.
- Rejects password lengths shorter than 8 characters.
- Automated tests check the password length, the absence of symbols when requested, and the rejection of lengths that are too short.
- The password length can be entered through an interactive prompt or specified using the `--longueur` option.
- If you enter something other than a number at the prompt, the program asks again.
- Displays the help message using `--help`.

## Installation

- Python version used: Python 3.14.8.
- Install `pytest` in Git Bash using the following command to run the tests:

```bash
py -m pip install pytest
```

## Usage

```bash
py mdp.py
```
Runs the program in Git Bash.

```bash
py mdp.py --longueur 20
```
Generates a 20-character password, including symbols.

```bash
py mdp.py --longueur 20 --sans-symboles
```
Generates a 20-character password without symbols.

## Options

- `--longueur`: specifies the desired password length.
- `--sans-symboles`: generates a password without symbols.
- `--help`: displays the program's help message and exits without generating anything.

## Tests

Run the tests using:

```bash
py -m pytest
```

Pytest searches for all functions whose names start with `test_`, runs them, and reports the result of each test separately.

## Project Structure

- `mdp.py`: main program.
- `test_mdp.py`: tests for the main program.
- `.gitignore`: prevents temporary and test-related files from being tracked by Git.

## Why `secrets` Instead of `random`?

`random` generates predictable numbers: a sequence calculated using a formula that can potentially be reproduced.

`secrets` relies on the operating system's random source, which is designed for cryptographic use. When generating a password, unpredictability is essential.

## Known Limitations

- Does not guarantee at least one digit, one uppercase letter, and one symbol in every password.

## Future Improvements

- Add the option to guarantee at least one digit, one uppercase letter, and one symbol in every generated password.