"""
What the Ask looks up before Claude starts: the facts that best match the question and its likely
datasets, for the page it was asked from. Claude then usually answers in one step instead of two or
three, and sees facts filed under topics it wouldn't have opened. It takes a few hundredths of a second.
"""
import json
import logging
import re
from typing import List, Optional

from sqlmodel import Session

from app.service.internal.ask.data_tools import get_data
from app.service.internal.ask.reference_tools import closest_facts

logger = logging.getLogger(__name__)

MAX_FOUND_FACTS = 60
MAX_FOUND_TOPICS = 3
MAX_CITATION = 110

# The datasets a question's words point to, the first ones first
TOPIC_WORDS = [
    ("question_two", r"tax cap|\bcaps?\b|budget|question 2|\bcuts?\b|levy"),
    ("enrollment", r"enrol|how many students|number of students|class sizes?|kindergart|grade \d|\bgrades\b"),
    ("staff", r"teacher|salar|\bstaff|pay (scale|schedule)"),
    ("spending", r"cost per|per student|per pupil|spend"),
    ("property_tax", r"\btax|valuation|assess"),
    ("adequacy_aid", r"state aid|adequacy|\bgrants?\b|swept"),
    ("special_education_aid", r"special education"),
    ("test_scores", r"scores?\b|proficien|reading|\bmath"),
    ("balance_sheet", r"fund balance|surplus|reserve"),
    ("graduation", r"graduat"),
    ("safety", r"absen|truan|bully|suspen|restraint"),
    ("efa", r"education freedom|\befas?\b"),
]


def likely_topics(question: str) -> List[str]:
    return [topic for topic, words in TOPIC_WORDS if re.search(words, question, re.IGNORECASE)][:MAX_FOUND_TOPICS]


def found_for(session: Session, registry, question: str, place: Optional[dict]) -> str:
    """The <found> block that follows a question asked from a district's or school's page, with its facts
    and datasets kept in the registry like a tool's; empty for a question from anywhere else."""
    district_id = place and (place["id"] if place.get("kind") == "district" else place.get("district_id"))
    if not district_id:
        return ""
    lines = []
    facts = closest_facts(session, district_id, question, MAX_FOUND_FACTS)
    if facts:
        for fact in facts:
            fact["citation"] = (fact["citation"] or "")[:MAX_CITATION]
        lines.append(json.dumps(registry.add_facts(facts)))
    # A school's own figures are Claude's to look up: which it needs depends on the question
    for topic in likely_topics(question) if place.get("kind") == "district" else []:
        try:
            lines.append(json.dumps(registry.add(get_data(session, topic, "district", district_id))))
        except Exception:
            # Claude can still look it up, or do without
            logger.warning("Couldn't gather %s for district %s", topic, district_id, exc_info=True)
    return "\n<found>\n" + "\n".join(lines) + "\n</found>" if lines else ""
