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
