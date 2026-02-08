import streamlit as st
from google import genai 
import os
from PIL import Image
from dotenv import load_dotenv

# ==========================================
# 1. ENVIRONMENT & API CONFIGURATION
# ==========================================
load_dotenv()

# The genai.Client automatically authenticates using the GEMINI_API_KEY 
# environment variable defined in your .env file.
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Utilizing the most stable and available model from the diagnostic list
MODEL_ID = "gemini-flash-latest" 

class MoroccoShieldAI:
    """
    Advanced Resilience Engine for Morocco's 2026 Crisis.
    Developed by Taha Chaabi, Ecole Centrale Casablanca.
    Designed to correlate maritime logistics with agricultural sustainability.
    """
    
    def analyze_logistics(self, maritime_data: str, news_context: str) -> str:
        """
        Performs high-level correlation between port operational status 
        and national fuel availability.
        """
        prompt = f"""
        TASK: Strategic Supply Chain Risk Assessment.
        CONTEXT: February 2026 Maritime Crisis in Morocco.
        DATA INPUT: Port Swells: {maritime_data} | News Reports: {news_context}
        
        GOAL: Predict the probability of diesel stockouts and provide actionable 
        logistical advice to safeguard the transport of critical agricultural goods.
        """
        try:
            # Invoking the Gemini 1.5/2.0 API via the unified 2026 SDK
            response = client.models.generate_content(
                model=MODEL_ID,
                contents=prompt
            )
            return response.text
        except Exception as e:
            return f"Logistics Analysis Error: {str(e)}"

    def assess_crop_damage(self, image: Image) -> str:
        """
        Multimodal Computer Vision assessment of flooded high-value crops (e.g., red berries).
        """
        prompt = """
        TASK: Multimodal Agricultural Damage Assessment.
        SCENARIO: Severe floods in the Loukkos and Gharb regions of Morocco.
        
        INSTRUCTIONS:
        1. Identify the crop type and estimate water-logging severity based on the imagery.
        2. Analyze the critical dependency on diesel fuel for water drainage pumps.
        3. Predict yield impact for the current export season.
        """
        try:
            # Leveraging Multimodal capabilities (Image + Text)
            response = client.models.generate_content(
                model=MODEL_ID,
                contents=[prompt, image]
            )
            return response.text
        except Exception as e:
            return f"Vision Analysis Error: {str(e)}"

# ==========================================
# 2. STREAMLIT UI DESIGN (Morocco Shield)
# ==========================================
st.set_page_config(
    page_title="Morocco Shield AI | National Resilience", 
    page_icon="🛡️",
    layout="wide"
)

def main():
    st.title("🛡️ Morocco Shield AI: National Resilience Dashboard")
    st.markdown(f"**System Status:** Operating on `{MODEL_ID}` (Google GenAI SDK 2026)")
    
    # Sidebar: Engineering and Academic Profile
    st.sidebar.title("Engineering Profile")
    st.sidebar.info(f"**Lead Engineer:** Taha Chaabi")
    st.sidebar.write("**Institution:** École Centrale Casablanca")
    st.sidebar.divider()
    st.sidebar.markdown("""
    **Project Scope:**
    Mitigating the Water-Energy-Food Nexus crisis during the February 2026 
    climatic disruptions in Morocco.
    """)
    
    # Dashboard Navigation Tabs
    tabs = st.tabs(["⛽ Energy & Logistics Security", "🍓 Agricultural Impact Analysis"])
    engine = MoroccoShieldAI()

    with tabs[0]:
        st.header("Maritime Infrastructure & Fuel Correlation")
        col1, col2 = st.columns([2, 1])
        
        with col1:
            m_input = st.text_area(
                "Maritime Swell Data (Source: Port Authorities)", 
                "High swells (5.8m) at Jorf Lasfar petroleum terminal. Unloading operations suspended."
            )
            n_input = st.text_area(
                "Logistics News / Social Feeds", 
                "Critical diesel stockouts reported across major stations in the Casablanca-Settat axis."
            )
            
            if st.button("Generate Strategic Risk Analysis"):
                with st.spinner("AI Engine Correlating Datasets..."):
                    result = engine.analyze_logistics(m_input, n_input)
                    st.markdown("### Strategic Assessment")
                    st.write(result)
        
        with col2:
            # Metric reflecting the current national resilience level
            st.metric("National Resilience Index", "Critical", delta="-12%", delta_color="inverse")
            st.warning("Immediate triage for agricultural fuel rationing recommended.")

    with tabs[1]:
        st.header("Multimodal Flood Monitoring (Computer Vision)")
        st.write("Upload drone or field imagery to assess regional agricultural damage.")
        
        up_file = st.file_uploader("Drop field imagery here (PNG, JPG, JPEG)", type=['png', 'jpg', 'jpeg'])
        
        if up_file:
            img = Image.open(up_file)
            st.image(img, caption="Aerial/Field Surveillance Data", width=600)
            
            if st.button("Execute Vision Assessment"):
                with st.spinner("Analyzing Visual Inundation Markers..."):
                    report = engine.assess_crop_damage(img)
                    st.success("Analysis Complete")
                    st.markdown(report)

    # Engineering Resilience Formula (Mathematical Grounding)
    st.divider()
    st.markdown("### Theoretical Resilience Model ($I_{Res}$)")
    st.latex(r"I_{Res} = \frac{Fuel_{Available}}{Delay_{Logistics} + Flood_{Severity}}")
    st.caption("This model weights energy reserves against climatic and logistical friction to prioritize intervention zones.")

if __name__ == "__main__":
    main()