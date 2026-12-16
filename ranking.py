def lexical_score(text: str, query: str) -> int:
    haystack = text.casefold()
    return sum(haystack.count(term) for term in query.casefold().split())

def rank_items(items: list[dict], query: str) -> list[dict]:
    return sorted(items, key=lambda item: lexical_score(
        item.get("title", "") + " " + item.get("description", ""), query), reverse=True)
