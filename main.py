"""
Multi-Agent AI Travel Planner — CLI Entry Point

Architecture:
    - 3 AI agents (planning, knowledge, compilation) for reasoning
    - 4 API services (flights, accommodation, activities, logistics) for real-time data
    - AI only handles analysis; data comes from real APIs

Usage:
    python main.py
"""

import os
import asyncio
from dotenv import load_dotenv

async def get_travel_plan(selected_request: str):
    from backend.crew.orchestrator import run_travel_pipeline

    async def silent_progress(step_key: str, label: str, status: str):
        pass  # no logs for UI

    result = await run_travel_pipeline(
        user_request=selected_request,
        progress_callback=silent_progress,
    )

    # ✅ Save file here
    output_file = "travel_itinerary.md"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(f"# Travel Itinerary\n\n")
        f.write(f"## Original Request\n\n{selected_request}\n\n")
        f.write(f"## Complete Itinerary\n\n{result}\n")

    return output_file  # 👈 IMPORTANT


async def main():
    load_dotenv()

    if not os.getenv("GROQ_API_KEY"):
        print("Error: GROQ_API_KEY not found in environment variables")
        return

    print("=" * 80)
    print("  🌍 MULTI-AGENT AI TRAVEL PLANNER v2.0")
    print("  Real-time data from APIs + AI-powered analysis")
    print("=" * 80)
    print()

    # =========================
    # 🔥 NEW: USER INPUT SECTION
    # =========================
    print("Enter your travel details:\n")
    
    origin = input("🛫 Where are you traveling FROM? ").strip()
    destination = input("📍 Where do you want to travel? ").strip()
    days = input("📅 How many days? ").strip()
    budget = input("💰 Budget per day (USD)? ").strip()
    travelers = input("👥 Number of travelers? ").strip()
    interests = input("🎯 Interests (food, art, adventure, etc.): ").strip()

    # Fallback defaults (important for stability)
    if not destination:
        destination = "Paris"
    if not days:
        days = "5"
    if not budget:
        budget = "200"
    if not travelers:
        travelers = "1"
    if not interests:
        interests = "food and culture"

    # Create dynamic request
    selected_request = f"""
   Plan a {days}-day trip from {origin} to {destination} for {travelers} traveler(s).
   Budget around ${budget}/day.
   Interested in {interests}.
   Provide flights, hotels, activities, and booking links.
   """

    print("\nUser Request:")
    print("-" * 80)
    print(selected_request.strip())
    print("-" * 80)
    print()

    try:
        from backend.crew.orchestrator import run_travel_pipeline

        print("Starting travel planning pipeline...\n")

        async def cli_progress(step_key: str, label: str, status: str):
            icon = "..." if status == "running" else "[done]"
            print(f"  {icon} {label}")

        result = await run_travel_pipeline(
            user_request=selected_request,
            progress_callback=cli_progress,
        )

        print()
        print("=" * 80)
        print("  ✅ TRAVEL PLANNING COMPLETE!")
        print("=" * 80)
        print()
        print(result)
        print("=" * 80)

        # Save to file
        output_file = "travel_itinerary.md"
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(f"# Travel Itinerary\n\n")
            f.write(f"## Original Request\n\n{selected_request}\n\n")
            f.write(f"## Complete Itinerary\n\n{result}\n")

        print(f"\n📁 Itinerary saved to: {output_file}")

    except Exception as e:
        print(f"\n❌ Error during execution: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())