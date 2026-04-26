import streamlit as st
import asyncio
from main import get_travel_plan

st.set_page_config(page_title="AI Travel Planner", layout="wide")

st.title("🌍 Multi-Agent AI Travel Planner")
st.write("Plan your trip with AI agents ✈️")

with st.form("travel_form"):
    col1, col2 = st.columns(2)

    with col1:
        origin = st.text_input("🛫 From", placeholder="New York")
        destination = st.text_input("📍 To", placeholder="Delhi")
        days = st.number_input("📅 Days", min_value=1, value=4)

    with col2:
        budget = st.number_input("💰 Budget per day (USD)", value=200)
        travelers = st.number_input("👥 Travelers", min_value=1, value=1)
        interests = st.text_input("🎯 Interests", placeholder="food, art")

    submit = st.form_submit_button("🚀 Generate Plan")

if submit:
    request = f"""
    Plan a {days}-day trip from {origin} to {destination} for {travelers} traveler(s).
    Budget around ${budget}/day.
    Interested in {interests}.
    Provide flights, hotels, activities, and booking links.
    """

    with st.spinner("Generating your travel plan..."):
        file_path = asyncio.run(get_travel_plan(request))

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    if "## Complete Itinerary" in content:
        content = content.split("## Complete Itinerary")[1]

    st.success("✅ Travel Plan Ready!")
    st.markdown("## ✈️ Your Itinerary")
    st.markdown(content)