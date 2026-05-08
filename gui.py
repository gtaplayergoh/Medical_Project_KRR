import customtkinter as ctk

# Initialize CustomTkinter with a modern theme
root = ctk.CTk()
root.title("Ontology-Based Medical Expert System")
root.geometry("800x600")
root.apply_theme(ctk.theme_dark())  # Apply dark theme for better UX

# Example modern UI element
symptom_entry = ctk.CTkEntry(root, placeholder_text="Enter symptoms...")
symptom_entry.pack(pady=10)

# Styled buttons
submit_btn = ctk.CTkButton(root, text="Submit", command=analyze_symptoms)
submit_btn.pack(pady=15)

# Other UI components (mirroring original structure but with CustomTkinter widgets)...

# Keep existing logic for ontology analysis and inference
# ... [rest of original gui.py logic adapted to CustomTkinter]

# Theme settings
root.tabView = ctk.CTkTabView(root)
root.tabView.add("Diagnosis")
root.tabView.pack(padx=20, pady=20)