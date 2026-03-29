# Mokyr Development Economics Simulation

This project is a Streamlit classroom simulation inspired by Joel Mokyr's argument that sustained growth comes from the interaction of useful knowledge, practical capability, openness to change, and limited resistance from vested interests.

## What the simulation shows

The app compares three stylized economies:

- `Economy A`: inventive, but politically blocked
- `Economy B`: open to change, but weak on implementation capacity
- `Economy C`: balanced across theory, practice, skills, and openness

Each round updates five stock variables on a `0-5` scale:

- `P`: propositional knowledge
- `S`: prescriptive knowledge
- `M`: mechanical competence
- `O`: openness to change
- `R`: resistance from incumbents

From those stocks, the simulation calculates:

- `I`: innovation score
- `A`: adoption score
- `gain`: round growth outcome
- `Y`: cumulative output

The main classroom claim is simple: invention alone is not enough. Economies take off when theory, practice, implementation skill, and openness reinforce one another over time.

## How the rounds work

Each round lets four actors respond:

- scientist
- artisan / tinkerer
- society / state
- incumbents

The app supports:

- simple scenario mode for fast demos
- advanced manual action mode
- a macro invention event in round 2
- a positive feedback rule that feeds successful growth back into future knowledge

## Setup with uv

Install `uv` on Windows PowerShell:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Or with WinGet:

```powershell
winget install --id=astral-sh.uv -e
```

Create and activate the virtual environment for this project:

```powershell
uv venv
.venv\Scripts\Activate.ps1
```

Install the project dependencies:

```powershell
uv sync --dev
```

## Run the app

```bash
streamlit run app.py
```

## Reading the output

Use the app to explain why:

- high resistance can block diffusion even when ideas exist
- openness is not enough without implementation capacity
- sustained growth is cumulative rather than a one-off invention story
- balanced economies are most likely to move from stagnation to acceleration or takeoff
