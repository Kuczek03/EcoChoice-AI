# 🌿 EcoChoice AI – Greenwashing & Sustainability Verifier

> **STEM2Connect AI Hackathon 2026 Submission**  
> **Track:** Sustainability (Climate, Resource Efficiency, and Living Well)  

---

## 📌 Problem & Impact

In today’s consumer market, sustainability is a major deciding factor for buyers. However, many brands engage in **greenwashing**—using vague, misleading, or unverified claims (e.g., *"100% eco-friendly"*, *"climate neutral"*) to attract environmentally conscious customers without offering real proof.

**EcoChoice AI** empowers consumers to see through deceptive marketing. By evaluating product descriptions, ingredient lists, and environmental claims in seconds, EcoChoice AI helps users make truly sustainable purchasing choices and encourages brand transparency.

---

## ✨ Features

- **Automated Greenwashing Detection:** Identifies misleading buzzwords, unverified eco-claims, and red flags.
- **EcoScore (0–100):** Calculates an objective sustainability score based on provided ingredient/material data and brand transparency.
- **Structured Red Flags & Real Benefits:** Separates marketing fluff from verified eco-friendly practices.
- **Sustainable Alternatives:** Suggests 2 actionable, genuinely greener alternative choices for the user.
- **Multi-language Support:** Built-in internationalization (English, Polish, Spanish, German) for global accessibility.
- **Preset Demo Products:** Built-in 1-click sample products for quick testing.

---

## 🤖 Use of AI & Attribution

This project relies on **Google Gemini Flash API** to perform natural language processing and structured data extraction.

### How AI contributes to the solution:
1. **Unstructured Text Analysis:** Gemini processes unstructured product specifications, marketing copies, and ingredient lists to detect subtle greenwashing patterns.
2. **Structured JSON Output:** The model uses strict schema constraints (`response_mime_type="application/json"`) to reliably populate the UI with calculated scores, red flags, and alternative recommendations.
3. **Reasoning & Synthesis:** Evaluates missing certifications or vague wording and generates actionable advice without hallucinations.

### AI Attribution & Development Tools:
- **Google Gemini API (`gemini-3.8-flash`):** Used as the core analysis engine.
- **AI Coding Assistance:** AI tools were used during development for drafting Streamlit UI boilerplate and structuring prompt engineering logic. All outputs were audited, refined, and tested by the team.

---

## 🛠️ Tech Stack & Architecture

- **Language:** Python 3.10+
- **Frontend / UI:** Streamlit
- **AI Engine:** Google GenAI SDK (`google-genai`) / Gemini Flash
- **Environment Management:** `python-dotenv`

---

## 🚀 How to Run Locally

### Prerequisites
- Python 3.10 or higher installed.
- A Google Gemini API key (available via Google AI Studio).

### Installation Steps

1. **Clone the repository:**
   ```bash
   git clone https://github.com//ecochoice-ai.git
   cd ecochoice-ai
   ```

2. **Create and activate a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install streamlit google-genai python-dotenv
   ```

4. **Set up your environment variables:**
   Create a `.env` file in the root directory and add your API key:
   ```env
   GEMINI_API_KEY=your_actual_gemini_api_key_here
   ```

5. **Run the application:**
   ```bash
   streamlit run app.py
   ```
   The app will automatically open in your default browser at `http://localhost:8501`.

---

## 📈 What We Learned & Challenges

- **Prompt Engineering for Precision:** We learned how to write strict system instructions to enforce JSON output formats while maintaining objective scoring criteria across multiple languages.
- **Structuring Unstructured Claims:** Marketing language is intentionally vague. Training the AI to identify missing information (e.g., lack of third-party certifications) as a red flag was a key milestone.
- **Future Roadmap:** We aim to expand EcoChoice AI into a browser extension that automatically scans e-commerce carts and integrates OCR for live scanning of physical product packaging.

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.
