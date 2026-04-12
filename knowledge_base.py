"""
Knowledge base for the Ontology-Based Medical Expert System.
Contains diseases, their weighted symptoms, and simple treatment suggestions.
The structure is beginner-friendly and allows easy addition of new diseases.
"""

from typing import Dict, Iterable, List, Set, Tuple

# Core disease-to-symptoms mapping with weights and treatment suggestions
DISEASES = {
    "Flu": {
        "symptoms": {"fever": 2, "cough": 2, "fatigue": 1, "headache": 1},
        "treatment": "Rest, hydration, and over-the-counter analgesics. Consult a doctor if symptoms worsen.",
    },
    "Common Cold": {
        "symptoms": {"cough": 2, "headache": 1, "fatigue": 1, "fever": 1},
        "treatment": "Rest, hydration, nasal decongestants, and warm fluids.",
    },
    "COVID-19": {
        "symptoms": {"fever": 2, "cough": 2, "fatigue": 2, "headache": 1},
        "treatment": "Isolate, get tested, consult a healthcare professional, rest, and hydrate.",
    },
    "Migraine": {
        "symptoms": {"headache": 3, "fatigue": 1},
        "treatment": "Rest in a dark, quiet room. Hydration and analgesics as needed.",
    },
    "Malaria": {
        "symptoms": {"high fever": 3, "headache": 2, "fatigue": 2},
        "treatment": "Seek immediate medical attention for diagnostic tests and antimalarial treatment.",
    },
    "Pneumonia": {
        "symptoms": {"high fever": 3, "cough": 3, "fatigue": 2, "headache": 1},
        "treatment": "Medical evaluation required. Antibiotics if prescribed, rest, and hydration.",
    },
}


def get_diseases():
    """
    Return the full disease dictionary.
    """
    return DISEASES


def get_all_symptoms():
    """
    Return a sorted list of all unique symptoms found in the knowledge base.
    """
    all_symptoms = set()
    for data in DISEASES.values():
        all_symptoms.update(data.get("symptoms", {}).keys())
    # Include common variants explicitly to ensure checkboxes appear even if not widely used
    baseline = {"fever", "high fever", "cough", "headache", "fatigue"}
    all_symptoms.update(baseline)
    return sorted(all_symptoms)


def add_disease(name, symptom_weights, treatment):
    """
    Add or update a disease entry.
    - name: str, the disease name
    - symptom_weights: dict[str, int], mapping symptom -> weight (positive integers)
    - treatment: str, simple treatment suggestion
    """
    DISEASES[name] = {
        "symptoms": dict(symptom_weights or {}),
        "treatment": treatment or "",
    }


# Static isA relationships (child -> parent)
IS_A: Dict[str, str] = {
    "high fever": "fever",
}


def get_is_a() -> Dict[str, str]:
    """
    Return the isA relationship dictionary (child -> parent).
    """
    return IS_A.copy()


def get_has_symptom() -> Dict[str, List[str]]:
    """
    Build hasSymptom relationships from the knowledge base (disease -> symptoms).
    """
    mapping: Dict[str, List[str]] = {}
    for disease, data in DISEASES.items():
        mapping[disease] = list(data.get("symptoms", {}).keys())
    return mapping


def expand_symptoms(selected: Iterable[str]) -> Set[str]:
    """
    Expand selected symptoms using isA relationships.
    If a specific symptom is selected (e.g., 'high fever'), include its parent ('fever').
    """
    selected_set: Set[str] = set(selected or [])
    # Propagate parent symptoms
    changed = True
    while changed:
        changed = False
        for child, parent in IS_A.items():
            if child in selected_set and parent not in selected_set:
                selected_set.add(parent)
                changed = True
    return selected_set


def get_ontology_relationships() -> Tuple[Dict[str, str], Dict[str, List[str]]]:
    """
    Return a tuple of (isA, hasSymptom) relationship dictionaries.
    """
    return (get_is_a(), get_has_symptom())

