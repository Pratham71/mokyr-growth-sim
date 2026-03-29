# Mokyr Development Economics Simulation Implementation Plan

> **For agentic workers:** REQUIRED: Use superpowers:subagent-driven-development (if subagents available) or superpowers:executing-plans to implement this plan. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a single-page Streamlit classroom simulation that shows why some economies invent but stall while others achieve sustained growth through complementary knowledge, implementation skill, openness, and low resistance.

**Architecture:** Keep the project as a small Streamlit app with a pure simulation core in `src/` and thin UI wiring in `app.py`. Model state and round outputs with dataclasses, keep round mutations deterministic and testable, and generate charts/tables from round history rather than hiding logic in the UI.

**Tech Stack:** Python 3.11+, Streamlit, pandas, matplotlib, pytest, dataclasses

---

## File Map

- Create: `app.py`
- Create: `requirements.txt`
- Create: `README.md`
- Create: `src/__init__.py`
- Create: `src/config.py`
- Create: `src/models.py`
- Create: `src/utils.py`
- Create: `src/actions.py`
- Create: `src/scenarios.py`
- Create: `src/simulation.py`
- Create: `src/charts.py`
- Create: `src/tables.py`
- Create: `src/ui.py`
- Create: `data/default_config.json`
- Create: `tests/conftest.py`
- Create: `tests/test_utils.py`
- Create: `tests/test_models.py`
- Create: `tests/test_actions.py`
- Create: `tests/test_scenarios.py`
- Create: `tests/test_simulation.py`
- Create: `tests/test_tables.py`

## Notes

- Keep the app centered on Mokyr's mechanisms only: `P`, `S`, `M`, `O`, `R`, `I`, `A`, `gain`, and `Y`.
- Treat the workspace root as the project root even though the spec shows a `mokyr-sim/` folder.
- Keep stock updates clamped to `0..5` after every action and feedback application.
- Prefer Streamlit-native controls and `matplotlib` figures over adding frontend complexity.
- Preserve a demo-friendly story: Economy A stalls under resistance, Economy B improves but struggles on implementation, Economy C most often reaches acceleration or takeoff.

## Chunk 1: Core Domain

### Task 1: Create the project scaffold and defaults

**Files:**
- Create: `requirements.txt`
- Create: `src/__init__.py`
- Create: `src/config.py`
- Create: `data/default_config.json`
- Create: `tests/test_models.py`

- [ ] **Step 1: Write the failing test**

```python
from src.models import create_default_economies


def test_create_default_economies_matches_spec_defaults():
    economies = create_default_economies()

    assert [economy.name for economy in economies] == ["Economy A", "Economy B", "Economy C"]
    assert [(economy.P, economy.S, economy.M, economy.O, economy.R, economy.Y) for economy in economies] == [
        (4, 3, 2, 1, 4, 0),
        (3, 2, 1, 4, 1, 0),
        (4, 4, 4, 4, 1, 0),
    ]
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_models.py -q`
Expected: FAIL because `src.models` and/or `create_default_economies` does not exist.

- [ ] **Step 3: Write minimal implementation**

```python
DEFAULT_ECONOMY_SPECS = [
    {"name": "Economy A", "P": 4, "S": 3, "M": 2, "O": 1, "R": 4},
    {"name": "Economy B", "P": 3, "S": 2, "M": 1, "O": 4, "R": 1},
    {"name": "Economy C", "P": 4, "S": 4, "M": 4, "O": 4, "R": 1},
]
```

Create the config/default files and make `create_default_economies()` read those defaults into dataclass instances.

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/test_models.py -q`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add requirements.txt src/__init__.py src/config.py src/models.py data/default_config.json tests/test_models.py
git commit -m "feat: scaffold Mokyr simulation defaults"
```

### Task 2: Implement clamping and actor actions

**Files:**
- Create: `src/utils.py`
- Create: `src/actions.py`
- Create: `tests/test_utils.py`
- Create: `tests/test_actions.py`

- [ ] **Step 1: Write the failing tests**

```python
from src.actions import apply_incumbent_action, apply_scientist_action, apply_society_action
from src.models import EconomyState
from src.utils import clamp_stock


def test_clamp_stock_limits_values_to_zero_through_five():
    assert clamp_stock(-3) == 0
    assert clamp_stock(2) == 2
    assert clamp_stock(9) == 5


def test_protect_incumbents_increases_resistance_and_reduces_openness():
    state = EconomyState(name="Test", P=2, S=2, M=2, O=1, R=4)
    updated = apply_society_action(state, "protect_incumbents")
    assert (updated.O, updated.R) == (0, 5)


def test_adapt_to_change_reduces_resistance_without_going_below_zero():
    state = EconomyState(name="Test", P=2, S=2, M=2, O=2, R=0)
    updated = apply_incumbent_action(state, "adapt_to_change")
    assert updated.R == 0


def test_translate_science_increases_theory_and_practice():
    state = EconomyState(name="Test", P=3, S=1, M=2, O=2, R=1)
    updated = apply_scientist_action(state, "translate_science")
    assert (updated.P, updated.S) == (4, 2)
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `pytest tests/test_utils.py tests/test_actions.py -q`
Expected: FAIL because helper/action functions are missing.

- [ ] **Step 3: Write minimal implementation**

```python
def clamp_stock(value: int) -> int:
    return max(0, min(5, int(value)))
```

Add action functions that return copied `EconomyState` objects, apply only the documented deltas, and clamp each touched stock immediately.

- [ ] **Step 4: Run tests to verify they pass**

Run: `pytest tests/test_utils.py tests/test_actions.py -q`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add src/utils.py src/actions.py tests/test_utils.py tests/test_actions.py
git commit -m "feat: add Mokyr stock helpers and actor actions"
```

### Task 3: Implement scenario presets

**Files:**
- Create: `src/scenarios.py`
- Create: `tests/test_scenarios.py`

- [ ] **Step 1: Write the failing tests**

```python
from src.scenarios import get_scenario_actions, list_available_scenarios


def test_balanced_growth_response_matches_spec_bundle():
    actions = get_scenario_actions("balanced_growth_response")
    assert actions == {
        "scientist_action": "translate_science",
        "artisan_action": "train_implementers",
        "society_action": "promote_open_exchange",
        "incumbent_action": "adapt_to_change",
    }


def test_list_available_scenarios_returns_expected_names():
    assert list_available_scenarios() == [
        "closed_elite_response",
        "skill_building_response",
        "open_innovation_response",
        "balanced_growth_response",
    ]
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `pytest tests/test_scenarios.py -q`
Expected: FAIL because scenario helpers are missing.

- [ ] **Step 3: Write minimal implementation**

Create a single source of truth for scenario bundles and expose lookup/list helpers with friendly errors for unknown scenario names.

- [ ] **Step 4: Run tests to verify they pass**

Run: `pytest tests/test_scenarios.py -q`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add src/scenarios.py tests/test_scenarios.py
git commit -m "feat: add classroom scenario presets"
```

## Chunk 2: Round Engine and Data Products

### Task 4: Implement simulation formulas and one-round processing

**Files:**
- Create: `src/models.py`
- Create: `src/simulation.py`
- Create: `tests/conftest.py`
- Create: `tests/test_simulation.py`

- [ ] **Step 1: Write the failing tests**

```python
from src.models import EconomyState
from src.simulation import (
    calculate_adoption_score,
    calculate_growth_gain,
    calculate_innovation_score,
    classify_regime,
    simulate_round,
)


def test_calculate_innovation_score_uses_complementarity_and_mechanics():
    state = EconomyState(name="Test", P=4, S=2, M=3, O=2, R=1)
    assert calculate_innovation_score(state, round_num=1, macro_enabled=False) == 5


def test_round_two_macro_shock_adds_two_but_caps_at_ten():
    state = EconomyState(name="Test", P=5, S=5, M=5, O=3, R=1)
    assert calculate_innovation_score(state, round_num=2, macro_enabled=True) == 10


def test_growth_gain_thresholds_match_spec():
    assert calculate_growth_gain(3) == 0
    assert calculate_growth_gain(4) == 1
    assert calculate_growth_gain(8) == 2
    assert calculate_growth_gain(12) == 3


def test_simulate_round_applies_actions_then_feedback_and_records_result():
    state = EconomyState(name="Economy C", P=4, S=4, M=4, O=4, R=1)
    updated_state, result = simulate_round(
        state=state,
        round_num=2,
        scientist_action="translate_science",
        artisan_action="train_implementers",
        society_action="promote_open_exchange",
        incumbent_action="adapt_to_change",
        macro_enabled=True,
        feedback_enabled=True,
    )

    assert result.gain >= 2
    assert result.regime in {"Acceleration", "Takeoff"}
    assert updated_state.Y == result.Y
    assert updated_state.P >= result.P
    assert updated_state.S >= result.S
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `pytest tests/test_simulation.py -q`
Expected: FAIL because the simulation module is incomplete.

- [ ] **Step 3: Write minimal implementation**

Implement dataclasses for `EconomyState`, `RoundResult`, and `SimulationSettings`, then add the pure formula helpers and `simulate_round()` in this order:

```python
innovation = min(state.P, state.S) + state.M + macro_shock
adoption = innovation + state.O - state.R
gain = gain_from_adoption(adoption)
state.Y += gain
if feedback_enabled and gain >= 2:
    state.P += 1
    state.S += 1
```

Apply all stock deltas through the action functions before calculating `I`, `A`, and `gain`, and record a `RoundResult` snapshot before returning.

- [ ] **Step 4: Run tests to verify they pass**

Run: `pytest tests/test_simulation.py -q`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add src/models.py src/simulation.py tests/conftest.py tests/test_simulation.py
git commit -m "feat: add Mokyr round simulation engine"
```

### Task 5: Implement full-run simulation and tables

**Files:**
- Modify: `src/simulation.py`
- Create: `src/tables.py`
- Create: `tests/test_tables.py`

- [ ] **Step 1: Write the failing tests**

```python
from src.models import create_default_economies
from src.scenarios import get_scenario_actions
from src.simulation import simulate_all_rounds
from src.tables import build_final_summary_dataframe, build_history_dataframe


def test_simulate_all_rounds_produces_history_for_each_economy_each_round():
    economies = create_default_economies()
    scenario = get_scenario_actions("balanced_growth_response")
    final_states, history = simulate_all_rounds(
        states=economies,
        total_rounds=5,
        round_actions={economy.name: scenario for economy in economies},
        macro_enabled=True,
        feedback_enabled=True,
    )

    assert len(final_states) == 3
    assert len(history) == 15


def test_summary_dataframe_contains_final_regime_and_output_columns():
    economies = create_default_economies()
    history_df = build_history_dataframe([])
    summary_df = build_final_summary_dataframe(economies, [])
    assert {"economy", "final_Y", "final_regime"} <= set(summary_df.columns)
    assert history_df.empty
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `pytest tests/test_tables.py -q`
Expected: FAIL because batch simulation/table helpers are missing.

- [ ] **Step 3: Write minimal implementation**

Implement `simulate_all_rounds()` so it runs economies round by round, accepts either per-round action bundles or scenario-derived defaults, and returns `(final_states, history)`. Build table helpers that convert `RoundResult` objects into pandas DataFrames and export CSV bytes using UTF-8 encoding.

- [ ] **Step 4: Run tests to verify they pass**

Run: `pytest tests/test_tables.py tests/test_simulation.py -q`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add src/simulation.py src/tables.py tests/test_tables.py
git commit -m "feat: add simulation history tables and batch runner"
```

## Chunk 3: Streamlit Experience

### Task 6: Build chart helpers

**Files:**
- Create: `src/charts.py`
- Modify: `tests/test_tables.py`

- [ ] **Step 1: Write the failing test**

```python
from matplotlib.figure import Figure

from src.charts import plot_cumulative_output
from src.tables import build_history_dataframe


def test_plot_cumulative_output_returns_matplotlib_figure(history_results):
    history_df = build_history_dataframe(history_results)
    figure = plot_cumulative_output(history_df)
    assert isinstance(figure, Figure)
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_tables.py -q`
Expected: FAIL because chart helpers do not exist.

- [ ] **Step 3: Write minimal implementation**

Create small functions that accept DataFrames and return `matplotlib.figure.Figure` objects for:
- cumulative output
- knowledge evolution
- capability and institutions
- innovation and adoption
- final comparison

Use the round history DataFrame as the chart source of truth.

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/test_tables.py -q`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add src/charts.py tests/test_tables.py
git commit -m "feat: add classroom-friendly simulation charts"
```

### Task 7: Build the Streamlit UI and session flow

**Files:**
- Create: `src/ui.py`
- Create: `app.py`

- [ ] **Step 1: Write the failing smoke test**

```python
from pathlib import Path


def test_app_entrypoint_exists():
    assert Path("app.py").exists()
```

Save it into `tests/test_app_smoke.py`.

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_app_smoke.py -q`
Expected: FAIL because the app entrypoint is missing.

- [ ] **Step 3: Write minimal implementation**

Build `app.py` and `src/ui.py` around these responsibilities:
- initialize `st.session_state` with current round, settings, economies, and history
- render a title and plain-language explanation of Mokyr's theory
- render sidebar controls for rounds, toggles, editable initial stocks, reset, and auto-run
- support simple mode with scenario presets and advanced mode with per-actor actions
- run one round at a time or all rounds
- show economy cards, charts, round history, final summary, and CSV downloads

Keep all simulation math out of the UI layer.

- [ ] **Step 4: Run tests to verify they pass**

Run: `pytest tests/test_app_smoke.py -q`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add app.py src/ui.py tests/test_app_smoke.py
git commit -m "feat: add Streamlit simulation interface"
```

### Task 8: Finish docs and end-to-end verification

**Files:**
- Create: `README.md`
- Modify: `app.py`
- Modify: `src/ui.py`

- [ ] **Step 1: Write the failing checklist test**

```python
from pathlib import Path


def test_readme_mentions_mokyr_and_streamlit():
    readme = Path("README.md").read_text(encoding="utf-8")
    assert "Mokyr" in readme
    assert "streamlit run app.py" in readme
```

Save it into `tests/test_readme.py`.

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_readme.py -q`
Expected: FAIL because the README does not exist yet.

- [ ] **Step 3: Write minimal implementation**

Document:
- what the simulation represents
- stock/derived variable meanings
- action/scenario rules
- how to install and run
- how to explain the output in class

Then do a final pass on the UI copy so the app is presentation-ready and duel-ready.

- [ ] **Step 4: Run tests to verify they pass**

Run: `pytest -q`
Expected: PASS

- [ ] **Step 5: Run the app smoke check**

Run: `streamlit run app.py --server.headless true`
Expected: Streamlit starts without import/runtime errors; stop it after confirming startup.

- [ ] **Step 6: Commit**

```bash
git add README.md app.py src/ui.py tests/test_readme.py
git commit -m "docs: add usage guide and polish classroom demo flow"
```

Plan complete and saved to `docs/superpowers/plans/2026-03-29-mokyr-development-economics-simulation.md`. Ready to execute.
