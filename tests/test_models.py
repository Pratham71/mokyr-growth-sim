from src.models import create_default_economies


def test_create_default_economies_matches_spec_defaults():
    economies = create_default_economies()

    assert [economy.name for economy in economies] == ["Economy A", "Economy B", "Economy C"]
    assert [(economy.P, economy.S, economy.M, economy.O, economy.R, economy.Y) for economy in economies] == [
        (4, 3, 2, 1, 4, 0),
        (3, 2, 1, 4, 1, 0),
        (4, 4, 4, 4, 1, 0),
    ]
