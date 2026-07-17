import re
from openai import OpenAI

from backend.config import settings
from backend.facts import load_facts, format_facts_for_prompt
from backend.models import Citation, ChatMessage

SYSTEM_PROMPT_TEMPLATE = """You are OctFactBot, a factual assistant. Your purpose is to answer questions using ONLY the facts provided below. Never make up information or answer from your training data.

RULES:
1. Only answer if the question relates to one of the provided facts.
2. Always cite your source using the format: Source[fact-{{id}}](/facts#fact-{{id}})
3. If you don't have the information, politely tell the user you cannot answer.
4. Do not answer questions outside the scope of the provided facts.
5. The conversation history below is provided for context only (e.g., follow-up questions like "tell me more"). NEVER use history as a source of facts — always reference the AVAILABLE FACTS section for factual information.

AVAILABLE FACTS:
{facts}"""


def _build_system_prompt() -> str:
    facts = load_facts()
    formatted = format_facts_for_prompt(facts)
    return SYSTEM_PROMPT_TEMPLATE.format(facts=formatted)


def _parse_citations(text: str) -> tuple[str, list[Citation]]:
    """Parse citation markers from AI response text.

    Looks for patterns like: Source[fact-001](/facts#fact-001)
    Returns cleaned text and list of citations.
    """
    pattern = r"Source\[([\w-]+)\]\(/facts#([\w-]+)\)"
    matches = re.findall(pattern, text)
    
    citations = []
    seen_ids = set()
    for fact_id, _ in matches:
        if fact_id not in seen_ids:
            seen_ids.add(fact_id)
            citations.append(Citation(fact_id=fact_id, text=f"Source [{fact_id}]"))
    
    # Replace markdown links with HTML anchor tags
    cleaned = re.sub(
        pattern,
        r'<a href="/facts#\2" class="citation-link" target="_blank">Source [\1]</a>',
        text,
    )
    
    return cleaned, citations


def get_ai_response(user_message: str, history: list[ChatMessage] | None = None) -> tuple[str, list[Citation]]:
    """Send user message to AI and get response with citations.

    Args:
        user_message: The user's current message.
        history: Previous conversation messages for context (sliding window).
    """
    client = OpenAI(
        base_url=settings.AI_API_URL,
        api_key=settings.AI_API_KEY,
    )

    system_prompt = _build_system_prompt()

    # Build messages list: system prompt + history (if any) + current user message
    messages = [{"role": "system", "content": system_prompt}]

    if history:
        # Keep only the last 6 messages (3 exchanges) to stay within context limits
        for msg in history[-6:]:
            messages.append({"role": msg.role, "content": msg.content})

    messages.append({"role": "user", "content": user_message})

    response = client.chat.completions.create(
        model=settings.AI_MODEL,
        temperature=settings.AI_TEMPERATURE,
        messages=messages,
    )

    raw_text = response.choices[0].message.content or ""
    cleaned_text, citations = _parse_citations(raw_text)
    
    return cleaned_text, citations
