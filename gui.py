"""
Tkinter GUI for the Ontology-Based Medical Expert System.
Provides symptom checkboxes, Diagnose action, and ontology graph visualization.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Dict, List

from knowledge_base import get_all_symptoms
from inference_engine import diagnose
from visualization import show_ontology_graph


class MedicalExpertGUI:
    """
    Encapsulates the GUI logic for symptom collection and result display.
    """

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Ontology-Based Medical Expert System with Weighted Reasoning")
        self.root.geometry("720x520")
        self._configure_style()
        self._build_widgets()

    def _configure_style(self):
        """
        Configure a clean, beginner-friendly UI style.
        """
        style = ttk.Style(self.root)
        try:
            style.theme_use("clam")
        except Exception:
            pass
        style.configure("TButton", padding=6)
        style.configure("TCheckbutton", padding=4)
        style.configure("Header.TLabel", font=("Segoe UI", 14, "bold"))
        style.configure("Subheader.TLabel", font=("Segoe UI", 11))
        style.configure("Result.TLabel", font=("Consolas", 10))

    def _build_widgets(self):
        """
        Build the main UI components: symptom checklist, buttons, and result area.
        """
        container = ttk.Frame(self.root, padding=10)
        container.pack(fill="both", expand=True)

        header = ttk.Label(container, text="Select Your Symptoms", style="Header.TLabel")
        header.pack(anchor="w", pady=(0, 10))

        # Symptom checklist
        self.symptom_vars: Dict[str, tk.BooleanVar] = {}
        symptom_frame = ttk.Frame(container)
        symptom_frame.pack(fill="x")

        symptoms = get_all_symptoms()
        # Arrange checkboxes in two columns for readability
        left = ttk.Frame(symptom_frame)
        right = ttk.Frame(symptom_frame)
        left.pack(side="left", fill="x", expand=True)
        right.pack(side="left", fill="x", expand=True)

        midpoint = (len(symptoms) + 1) // 2
        for i, s in enumerate(symptoms):
            var = tk.BooleanVar(value=False)
            self.symptom_vars[s] = var
            parent = left if i < midpoint else right
            cb = ttk.Checkbutton(parent, text=s, variable=var)
            cb.pack(anchor="w", pady=2)

        # Action buttons
        button_frame = ttk.Frame(container)
        button_frame.pack(fill="x", pady=(12, 8))
        diagnose_btn = ttk.Button(button_frame, text="Diagnose", command=self._on_diagnose)
        graph_btn = ttk.Button(button_frame, text="Show Ontology Graph", command=self._on_show_graph)
        diagnose_btn.pack(side="left", padx=(0, 8))
        graph_btn.pack(side="left")

        # Result header and label
        result_header = ttk.Label(container, text="Results", style="Subheader.TLabel")
        result_header.pack(anchor="w", pady=(10, 2))
        self.result_label = ttk.Label(container, text="Select symptoms and click Diagnose.", style="Result.TLabel", justify="left")
        self.result_label.pack(anchor="w", fill="x")

    def _selected_symptoms(self) -> List[str]:
        """
        Collect selected symptoms from the form.
        """
        return [s for s, var in self.symptom_vars.items() if var.get()]

    def _on_diagnose(self):
        """
        Callback to perform diagnosis and update the results label.
        """
        selected = self._selected_symptoms()
        if not selected:
            messagebox.showinfo("No Symptoms Selected", "Please select at least one symptom.", parent=self.root)
            return

        results = diagnose(selected, top_n=3)
        if not results:
            self.result_label.configure(text="No matching diseases found. Try selecting different symptoms.")
            return

        lines = []
        for idx, r in enumerate(results, start=1):
            line = (
                f"{idx}. {r['disease']} — Score: {r['score']}, Confidence: {r['confidence']}%\n"
                f"   Matched: {', '.join(r['matched']) if r['matched'] else 'None'}\n"
                f"   Treatment: {r['treatment']}"
            )
            lines.append(line)
        output = "\n\n".join(lines)
        self.result_label.configure(text=output)

    def _on_show_graph(self):
        """
        Callback to display the ontology graph visualization.
        """
        show_ontology_graph(self.root)


def run_app():
    """
    Entry point to launch the Tkinter application.
    """
    root = tk.Tk()
    app = MedicalExpertGUI(root)
    root.mainloop()

