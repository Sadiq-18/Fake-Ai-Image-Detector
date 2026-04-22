TruthLens AI Suite
Deepfake, AI Image & Media Authenticity Analysis Platform
TruthLens AI Suite is a prototype media verification platform designed to analyze uploaded images and estimate whether they are real, AI-generated, manipulated, or suspicious using visual heuristic signals and explainable scoring.
It provides an interactive dashboard with authenticity metrics, deepfake risk indicators, metadata trust estimation, anomaly scoring, and downloadable reports.

🚀 Features


📤 Upload JPG / JPEG / PNG images


🔍 Analyze image authenticity


🎭 Deepfake risk estimation


📊 Authenticity confidence score


📁 Metadata trust indicator


⚠️ Anomaly score analysis


🧠 Explainable forensic insights


📄 Downloadable scan report


💻 Interactive Streamlit dashboard



🛠️ Tech Stack


Python


Streamlit


OpenCV


Pillow


NumPy



📂 Project Structure
TruthLens-AI/│── backend/│   │── detector.py││── frontend/│   │── streamlit_app.py││── requirements.txt│── README.md

⚙️ Installation
1. Clone Repository
git clone https://github.com/your-username/TruthLens-AI.gitcd TruthLens-AI
2. Install Dependencies
pip install -r requirements.txt
3. Run Application
streamlit run frontend/streamlit_app.py

🧪 How It Works
TruthLens AI Suite currently uses lightweight image forensic heuristics to analyze:


Brightness consistency


Sharpness and micro-details


Edge quality


Contrast patterns


Metadata availability


Visual anomaly indicators


These signals are combined into authenticity and risk metrics.

📸 Dashboard Output
The platform displays:


Authenticity Score


Deepfake Risk


Metadata Trust


Anomaly Score


Final Verdict


Forensic Insights



🎯 Use Cases


Media authenticity verification


Detect suspicious AI-generated images


Educational computer vision prototype


Recruiter / portfolio showcase project


Foundation for future deepfake detection systems



🔮 Future Enhancements


CNN / EfficientNet trained model integration


Real AI-vs-Real dataset classification


Video deepfake detection


Reverse image search integration


Cloud deployment


User login & scan history database



⚠️ Disclaimer
This is an MVP prototype intended for educational and demonstration purposes. Current predictions are heuristic-based and not production-grade forensic judgments.
