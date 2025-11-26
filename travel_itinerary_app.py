import random
from typing import Dict, List

try:
    import streamlit as st
except ImportError:
    raise ImportError(
        "Streamlit is required to run this application. Install it via pip: pip install streamlit"
    )


def get_city_dataset() -> Dict[str, Dict[str, List[str]]]:
    """Return a small dataset of cities with attractions grouped by activity type.

    The data is deliberately minimal; in a real application this could be
    replaced by an LLM call or API to fetch current recommendations.
    """
    return {
        "Singapore": {
            "Museums": [
                "National Museum of Singapore",
                "Asian Civilisations Museum",
                "ArtScience Museum",
                "Peranakan Museum",
            ],
            "Outdoor": [
                "Gardens by the Bay",
                "Sentosa Beach",
                "Night Safari",
                "MacRitchie Reservoir Park",
            ],
            "Food": [
                "Maxwell Food Centre",
                "Newton Food Centre",
                "Chinatown Complex Food Centre",
                "Lau Pa Sat",
            ],
            "Shopping": [
                "Orchard Road",
                "Marina Bay Sands Shoppes",
                "Bugis Street",
                "VivoCity",
            ],
            "Nature": [
                "Singapore Botanic Gardens",
                "Pulau Ubin",
                "Bukit Timah Nature Reserve",
                "Labrador Nature Reserve",
            ],
        },
        "London": {
            "Museums": [
                "British Museum",
                "National Gallery",
                "Victoria and Albert Museum",
                "Science Museum",
            ],
            "Outdoor": [
                "Hyde Park",
                "Tower Bridge",
                "River Thames Cruise",
                "Hampstead Heath",
            ],
            "Food": [
                "Borough Market",
                "Camden Market",
                "Brick Lane Curry Houses",
                "Covent Garden",
            ],
            "Shopping": [
                "Oxford Street",
                "Regent Street",
                "Covent Garden",
                "Portobello Road Market",
            ],
            "Nature": [
                "Kew Gardens",
                "Richmond Park",
                "St James’s Park",
                "Greenwich Park",
            ],
        },
        "New York": {
            "Museums": [
                "Metropolitan Museum of Art",
                "Museum of Modern Art",
                "American Museum of Natural History",
                "Guggenheim Museum",
            ],
            "Outdoor": [
                "Central Park",
                "Brooklyn Bridge",
                "High Line",
                "Coney Island Boardwalk",
            ],
            "Food": [
                "Chelsea Market",
                "Katz’s Delicatessen",
                "Smorgasburg",
                "Little Italy",
            ],
            "Shopping": [
                "Fifth Avenue",
                "SoHo",
                "Times Square",
                "Chelsea Market Shops",
            ],
            "Nature": [
                "Prospect Park",
                "Brooklyn Botanic Garden",
                "Pelham Bay Park",
                "Fort Tryon Park",
            ],
        },
    }


def generate_itinerary(destination: str, days: int, preferences: List[str]) -> List[Dict[str, str]]:
    """Assemble a simple itinerary for the selected city.

    Each day consists of a single attraction. The function cycles through
    the user’s preferences and fills remaining days with random picks if
    necessary. Each itinerary item is returned with an explanation to
    support Guideline 11 (making clear why the system did what it did【756417609979530†L90-L101】).

    Args:
        destination: Name of the city chosen by the user.
        days: Number of days to plan for.
        preferences: Activity categories selected by the user.

    Returns:
        A list of dictionaries with ``activity`` and ``explanation`` keys.
    """
    dataset = get_city_dataset()
    city_data = dataset.get(destination, {})
    itinerary: List[Dict[str, str]] = []
    chosen_categories = preferences[:]  # make a copy
    # If the user didn’t select preferences, fall back to a default order
    if not chosen_categories:
        chosen_categories = list(city_data.keys())

    # Cycle through preferences to assign activities per day
    for i in range(days):
        # Determine the current category in a round‑robin manner
        category = chosen_categories[i % len(chosen_categories)]
        options = city_data.get(category, [])
        if options:
            # Pick an attraction not already used if possible
            available = [place for place in options if place not in [item["activity"] for item in itinerary]]
            if not available:
                available = options
            activity = random.choice(available)
            explanation = (
                f"Selected from the '{category}' category based on your preference. "
                f"This attraction is popular in {destination}."
            )
        else:
            # Fallback if category has no options
            all_places = sum(city_data.values(), [])
            activity = random.choice(all_places)
            explanation = (
                f"No available options in the '{category}' category. "
                f"Selected a random attraction in {destination}."
            )
        itinerary.append({"activity": activity, "explanation": explanation})
    return itinerary


def main() -> None:
    """Run the Streamlit app."""
    st.set_page_config(page_title="AI Travel Itinerary Planner", page_icon="🗺️")

    # Guideline 1 – Introductory blurb explaining what the system does【537127593446394†L90-L98】.
    st.title("AI Travel Itinerary Planner")
    st.markdown(
        """
        **Welcome!** This prototype helps you plan a multi‑day travel itinerary.
        Select a city, tell us how many days you're travelling, and choose the
        types of activities you enjoy. We'll propose one top attraction per day.

        _Example:_ Choose **Singapore**, set **3 days**, and select **Museums**
        and **Food** to receive a three‑day itinerary focussed on cultural and
        culinary experiences.
        """
    )

    # Guideline 2 – Make clear how well the system can do what it can do【912658709017562†L90-L100】.
    st.info(
        """
        **Limitations:** This is a simplified demo built from a small, manually
        curated dataset. Real LLMs can generate more personalised and
        comprehensive plans, but this prototype may not reflect all available
        attractions or individual constraints. Consider verifying suggestions
        with up‑to‑date travel resources.
        """
    )

    dataset = get_city_dataset()

    # Inputs: destination, days, and preferences (Guideline 7 – manual invocation)
    destination = st.selectbox("Choose your destination", list(dataset.keys()))
    days = st.slider("Number of days", min_value=1, max_value=7, value=3, step=1)
    all_categories = list(dataset[destination].keys())
    preferences = st.multiselect(
        "Select activity types you enjoy", all_categories, default=[]
    )

    # Generate itinerary on button click – explicit invocation【483297434553501†L90-L99】.
    if st.button("Generate itinerary"):
        itinerary = generate_itinerary(destination, days, preferences)
        st.subheader(f"Your {days}-day itinerary for {destination}")
        # Display each day with editable text and explanation (Guideline 9 and 11)
        for idx, item in enumerate(itinerary, start=1):
            st.write(f"### Day {idx}")
            # Text input allows users to correct or replace the suggested activity【946149238313554†L92-L99】.
            new_activity = st.text_input(
                label=f"Activity for Day {idx}",
                value=item["activity"],
                key=f"activity_{idx}",
            )
            # Display the explanation; users can toggle visibility
            with st.expander("Why this suggestion?", expanded=False):
                st.write(item["explanation"])
            # Save the possibly edited activity back into the itinerary list
            itinerary[idx - 1]["activity"] = new_activity

        # Button to save the edited itinerary
        if st.button("Save itinerary"):
            st.success("Your itinerary has been saved. Enjoy your trip!")

    # Global control to reset the interface (Guideline 17)
    if st.button("Start over"):
        st.experimental_rerun()


if __name__ == "__main__":
    main()
