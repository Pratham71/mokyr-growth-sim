import pytest

from src.models import RoundResult


@pytest.fixture
def history_results():
    return [
        RoundResult(
            round_num=1,
            economy="Economy A",
            scientist_action="research_science",
            artisan_action="refine_technique",
            society_action="protect_incumbents",
            incumbent_action="resist_change",
            P=5,
            S=4,
            M=2,
            O=0,
            R=5,
            I=6,
            A=1,
            gain=0,
            Y=0,
            regime="Stagnation",
        ),
        RoundResult(
            round_num=1,
            economy="Economy C",
            scientist_action="translate_science",
            artisan_action="train_implementers",
            society_action="promote_open_exchange",
            incumbent_action="adapt_to_change",
            P=5,
            S=5,
            M=5,
            O=5,
            R=0,
            I=10,
            A=15,
            gain=3,
            Y=3,
            regime="Takeoff",
        ),
    ]
