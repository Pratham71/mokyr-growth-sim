"""Static configuration for the Mokyr simulation."""

DEFAULT_TOTAL_ROUNDS = 5
STOCK_MIN = 0
STOCK_MAX = 5
INNOVATION_MAX = 10

DEFAULT_ECONOMY_SPECS = [
    {"name": "Economy A", "P": 4, "S": 3, "M": 2, "O": 1, "R": 4, "Y": 0},
    {"name": "Economy B", "P": 3, "S": 2, "M": 1, "O": 4, "R": 1, "Y": 0},
    {"name": "Economy C", "P": 4, "S": 4, "M": 4, "O": 4, "R": 1, "Y": 0},
]

SCIENTIST_ACTIONS = ("research_science", "translate_science")
ARTISAN_ACTIONS = ("refine_technique", "train_implementers")
SOCIETY_ACTIONS = ("promote_open_exchange", "support_technical_training", "protect_incumbents")
INCUMBENT_ACTIONS = ("resist_change", "adapt_to_change")

SCENARIO_PRESETS = {
    "closed_elite_response": {
        "scientist_action": "research_science",
        "artisan_action": "refine_technique",
        "society_action": "protect_incumbents",
        "incumbent_action": "resist_change",
    },
    "skill_building_response": {
        "scientist_action": "translate_science",
        "artisan_action": "train_implementers",
        "society_action": "support_technical_training",
        "incumbent_action": "adapt_to_change",
    },
    "open_innovation_response": {
        "scientist_action": "translate_science",
        "artisan_action": "refine_technique",
        "society_action": "promote_open_exchange",
        "incumbent_action": "adapt_to_change",
    },
    "balanced_growth_response": {
        "scientist_action": "translate_science",
        "artisan_action": "train_implementers",
        "society_action": "promote_open_exchange",
        "incumbent_action": "adapt_to_change",
    },
}
