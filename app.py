import streamlit as st
from openai import OpenAI
import json
import os
from dotenv import load_dotenv
from fpdf import FPDF

# 1. Page Configuration
st.set_page_config(page_title="TravelGenie AI", page_icon="🌍", layout="centered")
load_dotenv()

# 2. API Key Check
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    st.error("Missing OpenAI API Key! Please set it in your .env file.")
    st.stop()

client = OpenAI(api_key=api_key)


# 3. PDF Generation Function
def create_pdf(plan):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, f"Travel Itinerary: {plan['city']}", ln=True, align='C')
    pdf.ln(5)

    for day in plan["itinerary"]:
        pdf.set_font("Arial", 'B', 12)
        pdf.cell(0, 10, f"Day {day['day']}", ln=True)
        pdf.set_font("Arial", '', 11)
        for activity in day["activities"]:
            pdf.multi_cell(0, 8, f"- {activity}")
        pdf.set_font("Arial", 'I', 10)
        pdf.cell(0, 8, f"Local Tip: {day['local_tip']}", ln=True)
        pdf.ln(5)

    return pdf.output(dest='S').encode('latin-1')


# 4. Cached AI Function
@st.cache_data
def get_ai_response(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are an expert travel guide."},
            {"role": "user", "content": prompt}
        ],
        response_format={"type": "json_object"}
    )
    return json.loads(response.choices[0].message.content)


# 5. UI Layout (English)
st.title("🌍 TravelGenie AI")
st.markdown("Build your dream trip in seconds with advanced GPT-4o intelligence")

col1, col2 = st.columns(2)
with col1:
    city = st.text_input("Destination", placeholder="e.g. Paris, Tokyo...")
    days = st.number_input("Number of Days", min_value=1, max_value=30, value=3)
with col2:
    interests = st.text_input("Interests", placeholder="e.g. Museums, Shopping, Nature")
    budget = st.selectbox("Budget", ["Economy", "Standard", "Luxury"])

if st.button("Plan My Trip! ✨"):
    if not city:
        st.error("Please enter a destination.")
    else:
        with st.spinner("Designing your trip..."):
            try:
                prompt = (
                    f"Create a {days}-day itinerary for {city}. "
                    f"Interests: {interests}. Budget: {budget}. "
                    "Output ONLY a valid JSON with keys: 'city', 'itinerary' (list of days with 'day', 'activities', 'local_tip')."
                )

                # Calling the cached function
                plan = get_ai_response(prompt)

                st.success(f"✅ Your trip to {plan['city']} is ready!")

                # Display Itinerary
                for day in plan["itinerary"]:
                    with st.expander(f"📍 Day {day['day']}"):
                        for activity in day["activities"]:
                            st.write(f"- {activity}")
                        st.info(f"💡 Local Tip: {day['local_tip']}")

                st.markdown("---")

                # Download Buttons
                btn_col1, btn_col2 = st.columns(2)

                with btn_col1:
                    json_data = json.dumps(plan, indent=4)
                    st.download_button(
                        label="📥 Download JSON",
                        data=json_data,
                        file_name=f"{city}_itinerary.json",
                        mime="application/json"
                    )

                with btn_col2:
                    pdf_data = create_pdf(plan)
                    st.download_button(
                        label="📄 Download PDF",
                        data=pdf_data,
                        file_name=f"{city}_itinerary.pdf",
                        mime="application/pdf"
                    )

            except Exception as e:
                st.error(f"An error occurred: {str(e)}")

st.markdown("---")
st.caption("Developed by Eng. Mahfoud Abdulmolla | AI Engineer Associate Portfolio")