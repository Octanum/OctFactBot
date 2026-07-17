import json
from pathlib import Path
from typing import Optional

from backend.models import Fact

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
FACTS_FILE = DATA_DIR / "facts.json"


def load_facts() -> list[Fact]:
    """Load all facts from the JSON file."""
    if not FACTS_FILE.exists():
        return []
    with open(FACTS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    return [Fact(**item) for item in data]


def get_fact_by_id(fact_id: str) -> Optional[Fact]:
    """Get a single fact by its ID."""
    facts = load_facts()
    for fact in facts:
        if fact.id == fact_id:
            return fact
    return None


def format_facts_for_prompt(facts: list[Fact]) -> str:
    """Format facts into a string for the system prompt."""
    lines = []
    for fact in facts:
        lines.append(f"[{fact.id}] ({fact.category}) {fact.fact}")
    return "\n".join(lines)
