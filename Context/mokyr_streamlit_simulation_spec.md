# Mokyr Development Economics Simulation — Codex Build Spec

## 1) Project summary

Build a **Streamlit simulation app** for a Development Economics class assignment based on **Joel Mokyr’s theory of sustained economic growth through technological progress**.

The app should simulate why some economies have inventions but still **stall**, while others achieve **sustained growth**.

This is a **conceptual classroom simulation**, not a mathematically exact research model. The simulation should reflect the paper’s core logic through **actors, decisions/rules, outcomes, and a clear story**.

## 2) Assignment fit

The assignment rubric allows a **simplified simulation** using Excel, graphs, or any other mechanism, as long as it captures the **core logic** of the paper. The simulation should clearly show:

- actors
- decisions / rules
- observable outcomes
- the overall theory / story

The project will be used for:
- a short presentation
- a live simulation demo
- a duel where the team critiques the other team’s assumptions or simulation design

So the build should prioritize:
- conceptual clarity
- easy visuals
- fast interaction
- duel-ready logic

## 3) Core paper idea to simulate

The simulation should reflect Mokyr’s claim that sustained growth requires:

1. **Joint evolution of science and technology**
2. **Mechanical competence**
3. **A society open to change**
4. Low enough **resistance from vested interests**
5. A **positive feedback loop** between major inventions and cumulative improvements

The simulation should show that:
- inventions alone are not enough
- theory and practice must reinforce each other
- implementers matter, not just inventors
- openness matters
- resistance can block diffusion
- sustained growth emerges only when successful innovation feeds future knowledge and capability

## 4) Simulation design

### 4.1 Number of economies
Use **3 economies**.

- **Economy A:** inventive but blocked
- **Economy B:** open but weak in implementation
- **Economy C:** balanced and likely to take off

### 4.2 Number of rounds
Default to **5 rounds**.

### 4.3 Time meaning
Each round represents a development phase or historical stage.

## 5) Main simulation variables

Use these **7 variables**.

### Stock variables
These persist across rounds.

- **P** = Propositional knowledge
  - theory, science, understanding of natural phenomena
- **S** = Prescriptive knowledge
  - practical know-how, usable methods, production techniques
- **M** = Mechanical competence
  - artisans, implementers, engineers, tinkerers, technical skill
- **O** = Openness to change
  - willingness to accept innovation socially/institutionally
- **R** = Resistance
  - blocking power of incumbents, guilds, vested interests

### Derived variables
These are calculated each round.

- **I** = Innovation score
- **Y** = Cumulative output / growth score

## 6) Variable ranges

Use bounded integer scales.

### Stock variables
- `P, S, M, O, R` are integers from **0 to 5**

Interpretation:
- 0 = absent
- 1 = very weak
- 2 = weak
- 3 = moderate
- 4 = strong
- 5 = very strong

### Derived variables
- `I` roughly ranges from **0 to 10**
- `Y` starts at **0** and increases over rounds

### Clamp rule
After every update:

```python
value = max(0, min(5, value))
```

## 7) Initial default values

### Economy A
- P = 4
- S = 3
- M = 2
- O = 1
- R = 4
- Y = 0

### Economy B
- P = 3
- S = 2
- M = 1
- O = 4
- R = 1
- Y = 0

### Economy C
- P = 4
- S = 4
- M = 4
- O = 4
- R = 1
- Y = 0

## 8) Core equations

These are simplified translation rules based on the paper’s mechanisms.

### 8.1 Innovation score
Use complementarity between theory and practice plus implementation skill:

```python
I = min(P, S) + M
I = min(I, 10)
```

### 8.2 Adoption score
Innovation only matters if society accepts it and resistance does not block it.

```python
A = I + O - R
```

### 8.3 Growth gain by round
Convert adoption into growth categories.

```python
if A <= 3:
    gain = 0
elif A <= 7:
    gain = 1
elif A <= 11:
    gain = 2
else:
    gain = 3
```

### 8.4 Output update

```python
Y = Y + gain
```

## 9) Actions and round rules

Each round has actor choices. Stocks should usually change by at most **1 point** per round unless a special event is enabled.

### 9.1 Scientist actions
- **research_science** → `P + 1`
- **translate_science** → `P + 1`, `S + 1`

### 9.2 Artisan / tinkerer actions
- **refine_technique** → `S + 1`
- **train_implementers** → `M + 1`

### 9.3 Society / state actions
- **promote_open_exchange** → `O + 1`
- **support_technical_training** → `M + 1`
- **protect_incumbents** → `R + 1`, `O - 1`

### 9.4 Incumbent actions
- **resist_change** → `R + 1`
- **adapt_to_change** → `R - 1`

## 10) Positive feedback rule

This is the most important mechanism.

If the economy has a strong enough growth round, successful innovation should feed future knowledge.

Recommended default:

```python
if gain >= 2:
    P += 1
    S += 1
```

Optional stronger mode:

```python
if gain >= 2:
    P += 1
    S += 1
    O += 1
```

## 11) Macro invention event

Add a special event in **Round 2**.

Example meaning:
- steam engine
- major machine
- industrial process breakthrough

Implementation:

```python
macro_shock = 2 if round_num == 2 else 0
I = min(P, S) + M + macro_shock
I = min(I, 10)
```

This helps distinguish between:
- one-time breakthrough
- sustained cumulative progress

## 12) Expected trajectories

The simulation should visibly produce these paths:

### Economy A
- gets ideas
- remains blocked by high resistance
- should often show weak growth or stagnation

### Economy B
- is open to innovation
- lacks enough implementation capacity
- should improve, but often not fully take off

### Economy C
- combines knowledge, skill, and openness
- should show reinforcement over rounds
- should be the most likely to enter takeoff / sustained growth

## 13) Regime labels

Each round should classify the economy into a readable growth regime.

Suggested logic:

```python
if gain == 0:
    regime = "Stagnation"
elif gain == 1:
    regime = "Weak Growth"
elif gain == 2:
    regime = "Acceleration"
else:
    regime = "Takeoff"
```

## 14) Streamlit app requirements

Build a **single-page Streamlit app**.

### 14.1 Sidebar controls
Include:
- total rounds, default = 5
- editable initial values for each economy
- toggle: enable macro invention event
- toggle: enable positive feedback
- toggle: advanced mode
- button: reset simulation
- button: auto-run all rounds

### 14.2 Main page sections
Suggested sections:

1. **Project title and short explanation**
2. **Simulation controls**
3. **Current economy states**
4. **Round actions**
5. **Charts**
6. **Round results table**
7. **Final summary table**
8. **CSV export**

### 14.3 Economy cards
Show for each economy:
- P
- S
- M
- O
- R
- I
- A
- gain
- Y
- regime

## 15) Interaction model

There should be **two modes**.

### Mode A: simple mode
Use predefined scenario actions to make demo easier.

Suggested scenarios:
- **closed_elite_response**
- **skill_building_response**
- **open_innovation_response**
- **balanced_growth_response**

Each scenario applies a bundle of actor actions for the round.

### Mode B: advanced mode
Allow direct manual selection of all actor actions per economy per round.

For each economy, user can choose:
- scientist action
- artisan action
- society/state action
- incumbent action

## 16) Data model

Use either dataclasses or plain dictionaries.

### 16.1 Suggested dataclasses

```python
from dataclasses import dataclass

@dataclass
class EconomyState:
    name: str
    P: int
    S: int
    M: int
    O: int
    R: int
    Y: int = 0

@dataclass
class RoundResult:
    round_num: int
    economy: str
    scientist_action: str
    artisan_action: str
    society_action: str
    incumbent_action: str
    P: int
    S: int
    M: int
    O: int
    R: int
    I: int
    A: int
    gain: int
    Y: int
    regime: str
```

### 16.2 Session state
Use `st.session_state` to store:
- current round
- economy states
- round history
- simulation settings

## 17) File structure

Use this structure:

```text
mokyr-sim/
├─ app.py
├─ requirements.txt
├─ README.md
├─ src/
│  ├─ __init__.py
│  ├─ config.py
│  ├─ models.py
│  ├─ simulation.py
│  ├─ actions.py
│  ├─ scenarios.py
│  ├─ charts.py
│  ├─ tables.py
│  ├─ ui.py
│  └─ utils.py
├─ data/
│  └─ default_config.json
└─ tests/
   ├─ test_simulation.py
   ├─ test_actions.py
   └─ test_scenarios.py
```

## 18) File responsibilities

### `app.py`
- Streamlit entry point
- initializes app
- wires together controls, simulation logic, charts, and tables

### `src/config.py`
- app constants
- default economy values
- range bounds
- available action names
- chart labels

### `src/models.py`
- dataclasses for `EconomyState`, `RoundResult`, and possibly `SimulationSettings`

### `src/actions.py`
- low-level action functions that update state

### `src/scenarios.py`
- bundles of actions for simplified round execution

### `src/simulation.py`
- core simulation logic
- equations
- round processing
- positive feedback
- macro shock handling

### `src/charts.py`
- chart-building functions using pandas + matplotlib or Streamlit native charts

### `src/tables.py`
- round history DataFrame creation
- final summary DataFrame creation
- CSV export helper

### `src/ui.py`
- reusable UI blocks
- cards / metrics / control panels

### `src/utils.py`
- clamp helpers
- validation helpers
- label formatters

### `data/default_config.json`
- optional default settings that app loads at startup

### `tests/`
- unit tests for formulas, actions, and round behavior

## 19) Function names

Use these exact or similar function names.

### `src/utils.py`

```python
def clamp_stock(value: int) -> int:
    ...

def safe_int(value, fallback: int = 0) -> int:
    ...
```

### `src/models.py`

```python
def create_default_economies() -> list[EconomyState]:
    ...
```

### `src/actions.py`

```python
def apply_scientist_action(state: EconomyState, action: str) -> EconomyState:
    ...

def apply_artisan_action(state: EconomyState, action: str) -> EconomyState:
    ...

def apply_society_action(state: EconomyState, action: str) -> EconomyState:
    ...

def apply_incumbent_action(state: EconomyState, action: str) -> EconomyState:
    ...
```

### `src/simulation.py`

```python
def calculate_innovation_score(state: EconomyState, round_num: int, macro_enabled: bool) -> int:
    ...

def calculate_adoption_score(state: EconomyState, innovation_score: int) -> int:
    ...

def calculate_growth_gain(adoption_score: int) -> int:
    ...

def classify_regime(gain: int) -> str:
    ...

def apply_positive_feedback(state: EconomyState, gain: int, feedback_enabled: bool) -> EconomyState:
    ...

def simulate_round(
    state: EconomyState,
    round_num: int,
    scientist_action: str,
    artisan_action: str,
    society_action: str,
    incumbent_action: str,
    macro_enabled: bool,
    feedback_enabled: bool,
) -> tuple[EconomyState, RoundResult]:
    ...

def simulate_all_rounds(...):
    ...
```

### `src/scenarios.py`

```python
def get_scenario_actions(scenario_name: str) -> dict[str, str]:
    ...

def list_available_scenarios() -> list[str]:
    ...
```

### `src/tables.py`

```python
def build_history_dataframe(history: list[RoundResult]):
    ...

def build_final_summary_dataframe(states: list[EconomyState], history: list[RoundResult]):
    ...

def convert_dataframe_to_csv(df) -> bytes:
    ...
```

### `src/charts.py`

```python
def plot_cumulative_output(history_df):
    ...

def plot_knowledge_evolution(history_df, economy_name: str):
    ...

def plot_capability_institutions(history_df, economy_name: str):
    ...

def plot_innovation_adoption(history_df, economy_name: str):
    ...

def plot_final_comparison(summary_df):
    ...
```

### `src/ui.py`

```python
def render_header():
    ...

def render_sidebar_controls():
    ...

def render_economy_cards(current_states, latest_results):
    ...

def render_round_controls(...):
    ...

def render_results_tables(history_df, summary_df):
    ...
```

## 20) Scenario presets

These are useful for class demos.

### `closed_elite_response`
- scientist: `research_science`
- artisan: `refine_technique`
- society: `protect_incumbents`
- incumbent: `resist_change`

### `skill_building_response`
- scientist: `translate_science`
- artisan: `train_implementers`
- society: `support_technical_training`
- incumbent: `adapt_to_change`

### `open_innovation_response`
- scientist: `translate_science`
- artisan: `refine_technique`
- society: `promote_open_exchange`
- incumbent: `adapt_to_change`

### `balanced_growth_response`
- scientist: `translate_science`
- artisan: `train_implementers`
- society: `promote_open_exchange`
- incumbent: `adapt_to_change`

## 21) Charts to include

### 21.1 Cumulative output over rounds
- line chart
- x-axis = round
- y-axis = Y
- one line per economy

### 21.2 Knowledge evolution
- line chart
- show P and S over rounds
- allow selected economy filter

### 21.3 Capability and institutions
- line chart
- show M, O, R over rounds
- allow selected economy filter

### 21.4 Innovation and adoption
- line or bar chart
- show I and A over rounds
- allow selected economy filter

### 21.5 Final comparison
- grouped bar chart
- compare final P, S, M, O, R, Y across economies

## 22) Tables to include

### Round-by-round results table
Columns:
- round
- economy
- scientist_action
- artisan_action
- society_action
- incumbent_action
- P
- S
- M
- O
- R
- I
- A
- gain
- Y
- regime

### Final summary table
Columns:
- economy
- final_P
- final_S
- final_M
- final_O
- final_R
- final_Y
- final_regime

### CSV export
Provide a download button for:
- full history CSV
- optional summary CSV

## 23) UI expectations

The app should be presentation-friendly.

### Design goals
- clean layout
- large section headings
- readable charts
- low clutter
- simple interaction
- classroom-demo ready

### Top explanation block
Include a short plain-language explanation like:

> This simulation shows that sustained growth depends on useful knowledge, skilled implementers, openness to change, and low resistance. It compares economies that invent, adopt, stall, or take off over time.

## 24) Tech stack

### Required
- Python 3.11+
- Streamlit
- pandas
- matplotlib

### Optional
- altair
- plotly
- pydantic
- pytest

### Recommended minimal `requirements.txt`

```txt
streamlit>=1.35
pandas>=2.2
matplotlib>=3.8
pytest>=8.0
```

## 25) Non-goals

Do **not**:
- add FastAPI unless explicitly needed later
- turn this into a complex backend/frontend system
- introduce unrelated development economics models like Todaro or Solow
- overuse academic math
- make it look like a generic GDP simulator

This must stay centered on **Mokyr’s mechanisms**.

## 26) Acceptance criteria

The app is complete if it does all of the following:

1. Runs in Streamlit without errors
2. Simulates 3 economies over multiple rounds
3. Uses the 7 core variables
4. Correctly computes innovation, adoption, gain, and output
5. Supports round actions
6. Supports macro invention toggle
7. Supports positive feedback toggle
8. Shows readable charts
9. Shows round history and final summary tables
10. Exports results to CSV
11. Makes it easy to explain why some economies stall and others take off

## 27) Suggested implementation order

1. Create dataclasses and config
2. Implement stock clamping and low-level actions
3. Implement equations and `simulate_round`
4. Add session state storage
5. Build the basic Streamlit page
6. Add round controls
7. Add charts
8. Add tables and export
9. Add scenario presets
10. Add tests and cleanup

## 28) Suggested README content

The README should explain:
- what the simulation is about
- the meaning of each variable
- how the round logic works
- how to run the app
- how to interpret the graphs

Suggested quickstart:

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 29) Recommended Codex prompt

Build a Streamlit app for a classroom simulation based on Joel Mokyr’s theory of sustained growth through technological progress. The app should simulate 3 economies over 5 rounds using stock variables P, S, M, O, R on a 0–5 integer scale, where P is propositional knowledge, S is prescriptive knowledge, M is mechanical competence, O is openness to change, and R is resistance from vested interests. Derived variables are innovation I = min(P, S) + M capped at 10, adoption A = I + O - R, and cumulative output Y updated each round using gain = 0 if A <= 3, gain = 1 if A <= 7, gain = 2 if A <= 11, else gain = 3. Include actor actions for scientist, artisan, society/state, and incumbents; a macro invention shock in round 2; a positive feedback rule where strong growth increases future knowledge; charts for cumulative output, knowledge evolution, institutions/capability, and innovation/adoption; a full round history table; a final summary table; and CSV export. Use a clean file structure with app.py and modules for config, models, actions, simulation, scenarios, charts, tables, ui, and utils. Make the app presentation-friendly and easy to explain in class.

## 30) Build notes for Codex

Priority order:
- correctness of simulation logic
- clean code structure
- readable charts
- easy demo UX
- concise comments

Prefer:
- small pure functions
- predictable state updates
- minimal hidden side effects
- straightforward pandas DataFrame generation for history
- Streamlit-native simplicity over overengineering

## 31) Duel strategy implications

The app should make it easy to defend these points in class:
- invention alone is not enough
- practical skill matters as much as theory
- resistance can block diffusion
- openness changes outcomes
- sustained growth comes from feedback loops, not isolated breakthroughs

## 32) Source grounding notes

This spec is based on the uploaded rubric and the Mokyr paper summary used in the chat. The core grounding points are:
- the rubric allows simplified simulations that capture the core logic of the paper
- Mokyr emphasizes propositional knowledge, prescriptive knowledge, mechanical competence, openness to change, resistance, and positive feedback between science and technology

