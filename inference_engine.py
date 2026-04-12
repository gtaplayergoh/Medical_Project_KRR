"""
Inference engine implementing weighted reasoning.
Matches user symptoms to diseases, computes scores and confidence, and returns top results.
"""

from typing import Dict, List, Iterable

from knowledge_base import get_diseases, expand_symptoms


def _total_weight(symptom_weights: Dict[str, int]) -> int:
    """
    Compute the total possible weight for a disease (sum of all symptom weights).
    """
    return sum(int(w) for w in symptom_weights.values())


def _matched_weight(symptom_weights: Dict[str, int], user_symptoms: Iterable[str]) -> int:
    """
    Compute the weight contributed by user symptoms present in this disease's symptom set.
    """
    user_set = set(user_symptoms or [])
    return sum(int(w) for s, w in symptom_weights.items() if s in user_set)


def diagnose(selected_symptoms: Iterable[str], top_n: int = 3) -> List[dict]:
    """
    Diagnose probable diseases given selected user symptoms.
    - selected_symptoms: iterable of symptom names selected by the user
    - top_n: number of top diseases to return
    Returns a list of dicts with keys: disease, score, confidence, matched, treatment.
    """
    kb = get_diseases()
    expanded = expand_symptoms(selected_symptoms)

    results: List[dict] = []
    for disease, data in kb.items():
        symptom_weights: Dict[str, int] = data.get("symptoms", {})
        total = _total_weight(symptom_weights)
        score = _matched_weight(symptom_weights, expanded)
        confidence = (score / total * 100.0) if total > 0 else 0.0
        matched = sorted([s for s in symptom_weights.keys() if s in expanded])

        results.append(
            {
                "disease": disease,
                "score": score,
                "confidence": round(confidence, 2),
                "matched": matched,
                "treatment": data.get("treatment", ""),
            }
        )

    # Sort by score descending, then by confidence, then by name for stable ordering
    results.sort(key=lambda r: (-r["score"], -r["confidence"], r["disease"]))

    # Filter out diseases with zero score but keep at least some suggestions if none matched
    nonzero = [r for r in results if r["score"] > 0]
    if nonzero:
        return nonzero[:max(2, min(3, top_n))]
    else:
        # Return top diseases with highest total weight to guide user (optional behavior)
        # This maintains beginner-friendly output even with partial/empty input.
        return results[:max(2, min(3, top_n))]

