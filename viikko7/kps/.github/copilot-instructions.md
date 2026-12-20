# Copilot instructions

These instructions apply to `viikko7/kps/`, a small Python 3.14 rock-paper-scissors game with command-line and local web interfaces. Run commands from that directory.

## Commands

- Sync the environment: `uv sync`
- Run the game: `uv run python src/index.py`
- Run the web UI: `uv run python src/web_ui.py` and open `http://127.0.0.1:8000`
- Run the Robot Framework suite offline: `uv run --offline robot --pythonpath src --pythonpath tests tests/kps_victory.robot`
- Run one Robot test offline: `uv run --offline robot --pythonpath src --pythonpath tests --test "Player Wins Against Basic AI" tests/kps_victory.robot`

There are no configured build or lint commands. Robot tests exercise the UI over a local loopback server and do not require a browser or external network access.

## Architecture

- `src/index.py` handles the menu and delegates game selection to `KPSTehdas`.
- `src/kps_tehdas.py` maps menu choices to player-vs-player, basic-AI, or improved-AI game implementations.
- `src/kps.py` provides the shared game loop and the `TekoalyRajapinta` protocol. It records valid rounds through `Tuomari`.
- `src/kps_pelaaja_vs_pelaaja.py`, `src/kps_tekoaly.py`, and `src/kps_parempi_tekoaly.py` supply the second player's move behavior. The improved game feeds the first player's previous move back to its AI.
- `src/tuomari.py` tracks wins and draws. `src/tekoaly.py` implements the cycling basic AI, while `src/tekoaly_parannettu.py` stores a bounded history and uses observed move sequences to choose its next move.
- `src/web_ui.py` serves a local browser UI, reusing the AI implementations and `Tuomari` while maintaining its own round state for HTTP form submissions.

Modules import sibling files directly (for example, `from kps import KPS`); preserve this layout and run the entry point as shown above.

## Conventions

- Names, prompts, and game concepts use Finnish. The valid move tokens are `k` (kivi), `p` (paperi), and `s` (sakset).
- Game variants share `KPS`; AI implementations are passed through the `TekoalyRajapinta` protocol, which defines `anna_siirto()` and `aseta_siirto(siirto)`.
- Keep changes consistent with the exercise's existing small, direct class structure and public Finnish method names.


## Instructions
- When doing changes to the graphical UI do not make any changes to the existing game logic
- Make minimal changes to implement the capability asked for in the prompt. Do not make needlessly elaborate changes or too defensive code
- Tests should always be implemented to work completely offline without any calls over the internet