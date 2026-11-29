import os
import json
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

st.set_page_config(
    page_title="EcoChoice AI - Greenwashing Verifier",
    page_icon="🌿",
    layout="wide"
)

@st.cache_resource
def get_client():
    if not API_KEY:
        st.error("Missing API Key! Please ensure your .env file contains GEMINI_API_KEY.")
        st.stop()
    return genai.Client(api_key=API_KEY)

client = get_client()

TRANSLATIONS = {
    "English": {
        "title": "🌿 EcoChoice AI",
        "subtitle": "Greenwashing & Carbon Footprint Verifier",
        "description": "Analyze product claims, ingredient lists, or marketing descriptions to detect greenwashing and evaluate real environmental impact.",
        "lang_selector": "🌐 Select Language",
        "demo_header": "🧪 Quick Demo / Preset Examples",
        "demo_select": "Choose a sample product to auto-fill the form:",
        "demo_none": "Custom Input (Clear form)",
        "product_name_label": "Product Name",
        "product_name_ph": "e.g., EcoClean Organic Dish Soap",
        "category_label": "Product Category",
        "categories": ["Cosmetics & Household Cleaning", "Apparel & Textiles", "Food & Beverages", "Electronics", "Other"],
        "desc_label": "Product Description / Ingredients / Claims",
        "desc_ph": "Paste text from the online store, label ingredients, or manufacturer eco-claims...",
        "button": "🔍 Analyze Product",
        "warn_empty": "Please provide a product description or ingredients list.",
        "spinner": "Gemini is analyzing claims for greenwashing...",
        "header_results": "📊 Analysis Results",
        "score_label": "EcoScore",
        "risk_label": "Greenwashing Risk",
        "category_res_label": "Category",
        "red_flags_header": "⚠️ Detected Red Flags",
        "no_red_flags": "No explicit greenwashing tactics detected.",
        "benefits_header": "✅ Verified Eco Benefits",
        "no_benefits": "Insufficient evidence for verified eco-benefits.",
        "alts_header": "💡 Sustainable Alternatives"
    },
    "Polski": {
        "title": "🌿 EcoChoice AI",
        "subtitle": "Weryfikator Greenwashingu i Śladu Węglowego",
        "description": "Przeanalizuj opis, skład lub deklaracje ekologiczne produktu, aby wykryć greenwashing i poznać rzeczywisty wpływ na środowisko.",
        "lang_selector": "🌐 Wybierz język",
        "demo_header": "🧪 Szybkie Demo / Przykładowe Produkty",
        "demo_select": "Wybierz przykład, aby automatycznie wypełnić formularz:",
        "demo_none": "Własne dane (Wyczyść formularz)",
        "product_name_label": "Nazwa produktu",
        "product_name_ph": "np. Ekologiczny Płyn do Naczyń EcoClean",
        "category_label": "Kategoria produktu",
        "categories": ["Kosmetyki i chemia domowa", "Odzież i tekstylia", "Żywność i napoje", "Elektronika", "Inne"],
        "desc_label": "Opis produktu, skład lub deklaracje producenta",
        "desc_ph": "Wklej tekst ze strony sklepu, skład z etykiety lub obietnice marketingowe producenta...",
        "button": "🔍 Przeanalizuj produkt",
        "warn_empty": "Proszę wprowadzić opis lub skład produktu.",
        "spinner": "Gemini analizuje deklaracje pod kątem greenwashingu...",
        "header_results": "📊 Wyniki Analizy",
        "score_label": "EcoScore",
        "risk_label": "Ryzyko Greenwashingu",
        "category_res_label": "Kategoria",
        "red_flags_header": "⚠️ Wykryte zastrzeżenia (Red Flags)",
        "no_red_flags": "Nie wykryto jednoznacznych chwytów greenwashingowych.",
        "benefits_header": "✅ Potwierdzone zalety ekologiczne",
        "no_benefits": "Brak wystarczających dowodów na potwierdzone zalety.",
        "alts_header": "💡 Bardziej zrównoważone alternatywy"
    },
    "Español": {
        "title": "🌿 EcoChoice AI",
        "subtitle": "Verificador de Greenwashing y Huella de Carbono",
        "description": "Analiza las afirmaciones de productos, listas de ingredientes o descripciones para detectar el greenwashing y evaluar el impacto real.",
        "lang_selector": "🌐 Seleccionar idioma",
        "demo_header": "🧪 Demo Rápida / Ejemplos Predefinidos",
        "demo_select": "Elige un producto de ejemplo para autocompletar el formulario:",
        "demo_none": "Entrada personalizada (Limpiar formulario)",
        "product_name_label": "Nombre del producto",
        "product_name_ph": "ej., Jabón Ecológico EcoClean",
        "category_label": "Categoría del producto",
        "categories": ["Cosméticos y Limpieza", "Ropa y Textiles", "Alimentos y Bebidas", "Electrónica", "Otros"],
        "desc_label": "Descripción del producto / Ingredientes / Afirmaciones",
        "desc_ph": "Pega el texto de la tienda, ingredientes o promesas ecológicas del fabricante...",
        "button": "🔍 Analizar producto",
        "warn_empty": "Por favor proporciona una descripción o lista de ingredientes.",
        "spinner": "Gemini está analizando el producto...",
        "header_results": "📊 Resultados del Análisis",
        "score_label": "EcoScore",
        "risk_label": "Riesgo de Greenwashing",
        "category_res_label": "Categoría",
        "red_flags_header": "⚠️ Alertas detectadas (Red Flags)",
        "no_red_flags": "No se detectaron tácticas evidentes de greenwashing.",
        "benefits_header": "✅ Beneficios ecológicos verificados",
        "no_benefits": "Evidencia insuficiente de beneficios ecológicos verificados.",
        "alts_header": "💡 Alternativas sostenibles"
    },
    "Deutsch": {
        "title": "🌿 EcoChoice AI",
        "subtitle": "Greenwashing & CO2-Fußabdruck Prüfer",
        "description": "Analysieren Sie Produktversprechen, Inhaltsstoffe oder Beschreibungen, um Greenwashing zu erkennen und die Umweltauswirkung zu bewerten.",
        "lang_selector": "🌐 Sprache auswählen",
        "demo_header": "🧪 Schnelldemo / Beispielprodukte",
        "demo_select": "Wählen Sie ein Beispielprodukt aus:",
        "demo_none": "Eigene Eingabe (Formular leeren)",
        "product_name_label": "Produktname",
        "product_name_ph": "z.B. EcoClean Bio-Spülmittel",
        "category_label": "Produktkategorie",
        "categories": ["Kosmetik & Haushalt", "Kleidung & Textilien", "Lebensmittel & Getränke", "Elektronik", "Sonstiges"],
        "desc_label": "Produktbeschreibung / Inhaltsstoffe / Versprechen",
        "desc_ph": "Fügen Sie Text aus dem Shop, Inhaltsstoffe oder Umweltversprechen ein...",
        "button": "🔍 Produkt analysieren",
        "warn_empty": "Bitte geben Sie eine Produktbeschreibung oder Inhaltsstoffe an.",
        "spinner": "Gemini analysiert die Angaben auf Greenwashing...",
        "header_results": "📊 Testergebnisse",
        "score_label": "EcoScore",
        "risk_label": "Greenwashing-Risiko",
        "category_res_label": "Kategorie",
        "red_flags_header": "⚠️ Erkannte Warnsignale (Red Flags)",
        "no_red_flags": "Keine eindeutigen Greenwashing-Taktiken erkannt.",
        "benefits_header": "✅ Bestätigte Umweltvorteile",
        "no_benefits": "Unzureichende Nachweise für Umweltvorteile.",
        "alts_header": "💡 Nachhaltige Alternativen"
    }
}

PRESETS = {
    "English": [
        {
            "title": "🚨 Greenwashing Example: Fast Fashion Eco T-Shirt",
            "name": "Eco-Vibe Pure Nature T-Shirt",
            "category_idx": 1,  # Apparel & Textiles
            "desc": "100% Eco-friendly, green, and sustainable T-shirt! Made for eco-conscious heroes. Designed with planet love in mind. Packed in a recyclable plastic bag. Save the planet by wearing fashion!"
        },
        {
            "title": "🌱 Certified Sustainable: Organic Laundry Liquid",
            "name": "BioClean Zero Waste Laundry Detergent",
            "category_idx": 0,  # Cosmetics & Household Cleaning
            "desc": "Ingredients: 100% plant-based surfactants, fragrance-free, biodegradable according to OECD 301B tests. Certified by EU Ecolabel and Cradle to Cradle Gold. Packaging made from 100% post-consumer recycled (PCR) cardboard with water-soluble liner."
        },
        {
            "title": "⚡ Tech Device: Eco-Smart Smartphone 2026",
            "name": "GreenTech Phone 15",
            "category_idx": 3,  # Electronics
            "desc": "Features 70% recycled aluminum chassis and 100% recycled cobalt in the battery. Delivered in 100% fiber-based packaging without plastic wrap. Includes 7 years of OS updates to prevent electronic waste. EPEAT Gold registered."
        }
    ],
    "Polski": [
        {
            "title": "🚨 Przykład Greenwashingu: Koszulka Fast Fashion Eco",
            "name": "Eco-Vibe Pure Nature T-Shirt",
            "category_idx": 1,
            "desc": "W 100% ekologiczna, zielona i zrównoważona koszulka! Stworzona dla bohaterów ddbających o planetę. Zrobiona z miłością do środowiska. Zapakowana w plastikową torbę nadającą się do recyklingu. Ratuj planetę nosząc modę!"
        },
        {
            "title": "🌱 Certyfikowany Produkt Eko: Płyn do Prania",
            "name": "BioClean Zero Waste Płyn do Prania",
            "category_idx": 0,
            "desc": "Skład: 100% roślinne środki powierzchniowo czynne, bezzapachowy, biodegradowalny według testów OECD 301B. Certyfikowany przez EU Ecolabel oraz Cradle to Cradle Gold. Opakowanie wykonane w 100% z kartonu z recyklingu (PCR) z powłoką rozpuszczalną w wodzie."
        },
        {
            "title": "⚡ Elektronika: Eko-Smartfon 2026",
            "name": "GreenTech Phone 15",
            "category_idx": 3,
            "desc": "Obudowa wykonana w 70% z recyklingowanego aluminium, bateria zawiera 100% recyklingowanego kobaltu. Dostarczany w opakowaniu z włókien roślinnych bez folii. 7 lat gwarantowanych aktualizacji systemu w celu ograniczenia elektrośmieci. Certyfikat EPEAT Gold."
        }
    ],
    "Español": [
        {
            "title": "🚨 Ejemplo de Greenwashing: Camiseta Fast Fashion",
            "name": "Eco-Vibe Pure Nature T-Shirt",
            "category_idx": 1,
            "desc": "¡Camiseta 100% ecológica, verde y sostenible! Hecha para héroes ecológicos. Diseñada con amor por el planeta. Empacada en bolsa de plástico reciclable."
        },
        {
            "title": "🌱 Producto Sostenible Certificado: Detergente Bio",
            "name": "BioClean Zero Waste Detergente Líquido",
            "category_idx": 0,
            "desc": "Ingredientes: 100% tensioactivos vegetales, sin perfume, biodegradable según pruebas OECD 301B. Certificado por EU Ecolabel y Cradle to Cradle Gold."
        },
        {
            "title": "⚡ Electrónica: Teléfono Inteligente Ecológico",
            "name": "GreenTech Phone 15",
            "category_idx": 3,
            "desc": "Chasis de aluminio 70% reciclado y cobalto 100% reciclado en la batería. Empaque de fibra sin plástico. 7 años de actualizaciones del sistema. Registro EPEAT Gold."
        }
    ],
    "Deutsch": [
        {
            "title": "🚨 Greenwashing-Beispiel: Fast Fashion T-Shirt",
            "name": "Eco-Vibe Pure Nature T-Shirt",
            "category_idx": 1,
            "desc": "100% ökologisches, grünes und nachhaltiges T-Shirt! Für umweltbewusste Helden gemacht. In recycelbarer Plastiktüte verpackt. Rette den Planeten durch Mode!"
        },
        {
            "title": "🌱 Zertifiziertes Bio-Produkt: Waschmittel",
            "name": "BioClean Zero Waste Waschmittel",
            "category_idx": 0,
            "desc": "Inhaltsstoffe: 100% pflanzliche Tenside, parfumfrei, biologisch abbaubar nach OECD 301B. Zertifiziert durch EU Ecolabel und Cradle to Cradle Gold. Verpackung aus 100% Recyclingkarton."
        },
        {
            "title": "⚡ Elektronik: Öko-Smartphone 2026",
            "name": "GreenTech Phone 15",
            "category_idx": 3,
            "desc": "Gehäuse aus 70% recyceltem Aluminium und 100% recyceltem Kobalt im Akku. Verpackung ohne Plastik. 7 Jahre Betriebssystem-Updates zur Vermeidung von Elektromüll. EPEAT Gold registriert."
        }
    ]
}

top_col1, top_col2 = st.columns([3, 1])

with top_col2:
    selected_language = st.selectbox(
        "🌐 Language / Język",
        options=list(TRANSLATIONS.keys()),
        index=0  # English default
    )

t = TRANSLATIONS[selected_language]
current_presets = PRESETS[selected_language]

st.title(t["title"])
st.subheader(t["subtitle"])
st.markdown(t["description"])

st.divider()

st.markdown(f"### {t['demo_header']}")
preset_options = [t["demo_none"]] + [p["title"] for p in current_presets]

selected_preset_title = st.selectbox(
    t["demo_select"],
    options=preset_options,
    index=0
)

default_name = ""
default_cat_idx = 0
default_desc = ""

if selected_preset_title != t["demo_none"]:
    matching_preset = next(p for p in current_presets if p["title"] == selected_preset_title)
    default_name = matching_preset["name"]
    default_cat_idx = matching_preset["category_idx"]
    default_desc = matching_preset["desc"]

st.divider()

col1, col2 = st.columns([1, 1])

with col1:
    product_name = st.text_input(
        t["product_name_label"],
        value=default_name,
        placeholder=t["product_name_ph"]
    )
    product_category = st.selectbox(
        t["category_label"],
        options=t["categories"],
        index=default_cat_idx
    )

with col2:
    product_description = st.text_area(
        t["desc_label"],
        value=default_desc,
        placeholder=t["desc_ph"],
        height=130
    )

analyze_button = st.button(t["button"], use_container_width=True)

if analyze_button:
    if not product_description.strip():
        st.warning(t["warn_empty"])
    else:
        with st.spinner(t["spinner"]):
            
            system_instruction = f"""
            You are an expert in sustainability, carbon footprint analysis, and greenwashing detection.
            Your task is to analyze the provided product text and return a structured JSON response.
            
            IMPORTANT: All text fields inside the JSON output MUST be written in the following language: {selected_language}.
            
            The JSON structure MUST strictly contain these keys:
            - "eco_score": integer between 0 and 100 (0 = severe greenwashing/eco-unfriendly, 100 = genuinely sustainable)
            - "greenwashing_risk": string (One of: "High", "Medium", "Low" translated into {selected_language})
            - "verdict_summary": string (2-3 sentences summarizing real environmental impact in {selected_language})
            - "red_flags": list of strings (detected misleading marketing claims or missing evidence in {selected_language})
            - "real_benefits": list of strings (verified sustainable practices/benefits in {selected_language})
            - "alternatives": list of 2 objects, each containing keys "name" and "why_better" (translated into {selected_language})
            
            Return ONLY raw valid JSON. Do not add markdown headers or prose outside the JSON payload.
            """

            prompt = f"""
            Product Name: {product_name}
            Category: {product_category}
            Product Description / Eco Claims:
            {product_description}
            """

            try:
                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        system_instruction=system_instruction,
                        response_mime_type="application/json",
                        temperature=0.2
                    )
                )

                result = json.loads(response.text)

                st.divider()
                st.header(t["header_results"])

                res_col1, res_col2, res_col3 = st.columns(3)
                
                score = result.get("eco_score", 50)
                risk = result.get("greenwashing_risk", "Medium")
                
                res_col1.metric(t["score_label"], f"{score} / 100")
                res_col2.metric(t["risk_label"], risk)
                res_col3.metric(t["category_res_label"], product_category)

                st.progress(score / 100)

                st.markdown(f"**Summary:** {result.get('verdict_summary', '')}")

                st.divider()

                col_flags, col_goods = st.columns(2)

                with col_flags:
                    st.subheader(t["red_flags_header"])
                    flags = result.get("red_flags", [])
                    if flags:
                        for flag in flags:
                            st.markdown(f"- ❌ {flag}")
                    else:
                        st.write(t["no_red_flags"])

                with col_goods:
                    st.subheader(t["benefits_header"])
                    goods = result.get("real_benefits", [])
                    if goods:
                        for good in goods:
                            st.markdown(f"- 🌱 {good}")
                    else:
                        st.write(t["no_benefits"])

                st.divider()

                st.subheader(t["alts_header"])
                alts = result.get("alternatives", [])
                for alt in alts:
                    st.markdown(f"* **{alt.get('name')}**: {alt.get('why_better')}")

            except Exception as e:
                st.error(f"Error communicating with Gemini API: {e}")