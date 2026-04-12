"""
Ontology graph visualization using networkx and matplotlib.
Gracefully informs the user if the required libraries are not installed.
"""

from typing import Dict, List, Tuple
from tkinter import messagebox

from knowledge_base import get_diseases, get_ontology_relationships


def show_ontology_graph(root_window) -> None:
    """
    Render the ontology graph (diseases and symptoms) with relationships.
    - Nodes: Diseases and Symptoms
    - Edges: hasSymptom (disease -> symptom), isA (child -> parent)
    """
    try:
        import networkx as nx
        import matplotlib
        # Prefer TkAgg backend for Tkinter integration
        try:
            matplotlib.use("TkAgg")
        except Exception:
            pass
        import matplotlib.pyplot as plt
    except Exception as e:
        messagebox.showerror(
            "Visualization Error",
            "Required libraries not found.\n"
            "Please install 'networkx' and 'matplotlib' to view the ontology graph.\n\n"
            f"Details: {e}",
            parent=root_window,
        )
        return

    kb = get_diseases()
    is_a, has_symptom = get_ontology_relationships()

    # Build a directed graph
    G = nx.DiGraph()

    # Add disease and symptom nodes with a 'kind' attribute
    for disease in kb.keys():
        G.add_node(f"D:{disease}", kind="disease")
    symptoms = set()
    for items in has_symptom.values():
        symptoms.update(items)
    # Include parents from isA to ensure they appear even if not in KB
    symptoms.update(is_a.values())
    symptoms.update(is_a.keys())
    for symptom in sorted(symptoms):
        G.add_node(f"S:{symptom}", kind="symptom")

    # Add hasSymptom edges (disease -> symptom)
    for disease, syms in has_symptom.items():
        for s in syms:
            G.add_edge(f"D:{disease}", f"S:{s}", rel="hasSymptom")

    # Add isA edges (child -> parent)
    for child, parent in is_a.items():
        G.add_edge(f"S:{child}", f"S:{parent}", rel="isA")

    # Layout for visualization
    pos = nx.spring_layout(G, seed=42, k=0.8)

    # Separate nodes by kind
    disease_nodes = [n for n, d in G.nodes(data=True) if d.get("kind") == "disease"]
    symptom_nodes = [n for n, d in G.nodes(data=True) if d.get("kind") == "symptom"]

    # Draw nodes
    nx.draw_networkx_nodes(G, pos, nodelist=disease_nodes, node_color="#ff6666", node_shape="s", label="Diseases")
    nx.draw_networkx_nodes(G, pos, nodelist=symptom_nodes, node_color="#66cc66", node_shape="o", label="Symptoms")

    # Draw edges by relationship type
    has_edges = [(u, v) for u, v, a in G.edges(data=True) if a.get("rel") == "hasSymptom"]
    isa_edges = [(u, v) for u, v, a in G.edges(data=True) if a.get("rel") == "isA"]

    nx.draw_networkx_edges(G, pos, edgelist=has_edges, edge_color="#1f78b4", arrows=True, width=1.5)
    nx.draw_networkx_edges(G, pos, edgelist=isa_edges, edge_color="#777777", style="dashed", arrows=True, width=1.2)

    # Draw labels without prefixes
    def clean_label(n: str) -> str:
        return n.split(":", 1)[1] if ":" in n else n

    labels = {n: clean_label(n) for n in G.nodes()}
    nx.draw_networkx_labels(G, pos, labels=labels, font_size=9)

    # Legend and title
    plt.title("Ontology Graph: Diseases, Symptoms, and Relationships")
    plt.axis("off")
    plt.tight_layout()
    plt.show()

