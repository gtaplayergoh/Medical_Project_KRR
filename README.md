# 🩺 Ontology-Based Medical Expert System

An open-source, modular Medical Expert System built with Python. This project utilizes **Ontology Relationships** and **Weighted Reasoning** to provide intelligent diagnostic suggestions. 

We are building a robust knowledge-based system and **we welcome contributions** from developers, medical professionals, and data scientists to help make this a professional-grade tool.

---

## 🌟 Key Features

- **Weighted Inference Engine**: Dynamic probability calculation based on symptom weights and confidence scores.
- **Medical Ontology**: Implements `isA` (subsumption) logic. (e.g., "High Fever" inherits properties of "Fever").
- **Knowledge-Based Reasoning**: Decoupled knowledge base and inference engine for easy scalability.
- **Interactive Visualization**: Real-time graph rendering of the ontology using NetworkX and Matplotlib.
- **Modular Architecture**: Clean separation of GUI, Logic, and Knowledge Base.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.12+
- `pip` (Python package manager)

### Installation
1. **Clone the repository:**
   ```bash
   git clone https://github.com/i-AneesAhmed/Medical_Project_KRR.git
   cd Medical_Project_KRR

2. **Install dependencies**
   pip install networkx matplotlib
  (And also local libraries)

4. **Run the application from**
   python main.py

**Screen Shots**
1. **Interface**
<img width="544" height="419" alt="image" src="https://github.com/user-attachments/assets/935a70a9-6540-485c-aecb-994dc57a61cf" />

2. **Ontology Interface**
<img width="484" height="421" alt="image" src="https://github.com/user-attachments/assets/d61361f9-e09f-486c-9291-8a619d177bea" />

## 🤝 How to Contribute
We aim to make this project a standard for open-source medical reasoning tools. You can contribute in the following ways:

### 1. Expand the Knowledge Base
Add more diseases, symptoms, and weighted relationships in knowledge_base.py . We specifically need more specialized medical domains (e.g., Cardiology, Pediatrics).

### 2. Improve the Reasoning Engine
Enhance inference_engine.py with more complex logic, such as:

- Fuzzy logic for symptom severity.
- Probabilistic reasoning (Bayesian networks).
- Support for multi-level ontology chains.
### 3. UI/UX Enhancements
Refactor gui.py to modern frameworks like PyQt6 or CustomTkinter for a more professional look and feel.

### 4. Documentation
Help us write better docstrings, unit tests, and medical validation guides.

## 🛠 Project Structure
- main.py : Entry point.
- gui.py : Tkinter-based interface.
- knowledge_base.py : The "Brain" (Facts + Ontology).
- inference_engine.py : Reasoning logic.
- visualization.py : Graph rendering logic.
## 📜 License
This project is licensed under the MIT License - see the LICENSE file for details.

## ⚠️ Disclaimer
This project is for educational purposes and is NOT a medical diagnostic tool. Always consult a certified healthcare professional.

  
