import math
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

# --- 1. Page Configuration ---
st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="✈️",
    layout="wide"
)

# --- 2. Knowledge Base: Interest Category Mapping ---
INTEREST_CATEGORIES = {
    "All Interests": [],
    "Historical & Heritage": [
        "Fort", "Palace", "Monument", "Tomb", "Tombs", "Mausoleum",
        "Historical", "Ruins", "Stepwell", "Haveli", "Landmark",
        "War Memorial", "Prehistoric Site"
    ],
    "Spiritual & Religious": [
        "Temple", "Temples", "Church", "Gurudwara", "Mosque", "Monastery",
        "Ashram", "Religious Complex", "Religious Shrine", "Religious Site",
        "Spiritual Center", "Ghat", "Synagogue"
    ],
    "Nature & Outdoors": [
        "Beach", "Lake", "Waterfall", "Park", "Botanical Garden", "Eco Park",
        "Garden", "Hill", "Mountain Pass", "Mountain Peak", "Peak", "Valley",
        "Viewpoint", "Sunrise Point", "Island", "River Island", "Natural Feature",
        "Desert", "Cave", "Spring"
    ],
    "Wildlife & Adventure": [
        "National Park", "Wildlife Sanctuary", "Bird Sanctuary", "Zoo",
        "Adventure Sport", "Ski Resort", "Trekking"
    ],
    "Museums & Culture": [
        "Museum", "Science", "Cultural", "Memorial", "Observatory",
        "Film Studio", "Sculpture Garden"
    ],
    "Entertainment & Relaxation": [
        "Amusement Park", "Theme Park", "Entertainment", "Market",
        "Street", "Mall", "Promenade", "Resort", "Commercial Complex"
    ]
}


# --- 3. Data Loading and Cleaning ---
@st.cache_data
def load_unified_data(csv_path="travel_planner_unified.csv"):
    """
    Loads the unified CSV dataset and separates attractions and cuisines.
    """
    df = pd.read_csv(csv_path)

    # Filter attractions
    attractions = df[df["record_type"] == "attraction"].copy()
    attractions["city"] = attractions["city"].astype(str).str.strip()
    attractions["name"] = attractions["name"].astype(str).str.strip()
    attractions["category"] = attractions["category"].astype(str).str.strip()
    attractions["weekly_off"] = attractions["weekly_off"].fillna("None")
    attractions["rating"] = pd.to_numeric(attractions["rating"], errors="coerce").fillna(4.0)
    attractions["cost_inr"] = pd.to_numeric(attractions["cost_inr"], errors="coerce").fillna(0.0)
    attractions["duration_hours"] = pd.to_numeric(attractions["duration_hours"], errors="coerce").fillna(2.0)

    # Filter cuisines
    cuisines = df[df["record_type"] == "cuisine"].copy()
    cuisines["state"] = cuisines["state"].astype(str).str.strip()
    cuisines["diet"] = cuisines["diet"].astype(str).str.strip().str.lower()
    cuisines["name"] = cuisines["name"].astype(str).str.strip()

    cities = sorted(attractions["city"].unique().tolist())
    return attractions, cuisines, cities


# --- 4. Intelligent Agent Decision-Making Functions ---
def recommend_attractions(attractions_df, destination, interest="All Interests", budget=None, travellers=1):
    """
    Evaluates condition-action rules:
    Rule 1: Filter by destination city.
    Rule 2: Filter by interest category.
    Rule 3: Check entrance fee affordability.
    Rule 4: Rank attractions by rating (highest first).
    """
    reasons = []

    # Rule 1: Destination filtering
    city_places = attractions_df[attractions_df["city"].str.lower() == destination.strip().lower()].copy()
    if city_places.empty:
        reasons.append(f"Destination '{destination}' not found in the dataset.")
        return city_places, reasons

    reasons.append(f"Rule 1 (Destination Match): Found {len(city_places)} attractions in {destination}.")
    matched = city_places

    # Rule 2: Interest category filtering
    if interest != "All Interests" and interest in INTEREST_CATEGORIES:
        allowed = [cat.lower() for cat in INTEREST_CATEGORIES[interest]]
        interest_matches = city_places[city_places["category"].str.lower().isin(allowed)]

        if not interest_matches.empty:
            matched = interest_matches
            reasons.append(f"Rule 2 (Interest Match): Filtered {len(matched)} attractions for '{interest}'.")
        else:
            reasons.append(f"Rule 2 (Interest Fallback): No attractions strictly categorized as '{interest}' in {destination}. Retained all top attractions in {destination}.")
    else:
        reasons.append("Rule 2 (General Interest): Included all attraction categories without filtering.")

    # Rule 3: Budget check on entrance fees
    if budget is not None and budget > 0 and travellers > 0:
        max_fee_per_person = budget / travellers
        affordable = matched[matched["cost_inr"] <= max_fee_per_person]
        if not affordable.empty:
            matched = affordable
            reasons.append(f"Rule 3 (Budget Check): Selected places with entrance fee <= Rs. {max_fee_per_person:,.0f} per person.")
        else:
            reasons.append("Rule 3 (Budget Fallback): All attractions exceed threshold; retained closest matches.")

    # Rule 4: Quality ranking by rating
    ranked = matched.sort_values(by="rating", ascending=False)
    reasons.append("Rule 4 (Quality Ranking): Ranked matching attractions by rating (highest first).")

    return ranked, reasons


def build_itinerary(recommended_df, num_days):
    """
    Arranges recommended attractions into a day-by-day plan.
    Allocates up to 3 attractions per day (Morning, Afternoon, Evening) without duplicates.
    """
    itinerary = {}
    places_list = recommended_df.to_dict(orient="records")
    total_available = len(places_list)
    place_index = 0

    for day in range(1, num_days + 1):
        day_schedule = []
        for slot in ["Morning", "Afternoon", "Evening"]:
            if place_index < total_available:
                place = places_list[place_index]
                day_schedule.append({
                    "slot": slot,
                    "name": place["name"],
                    "category": place["category"],
                    "rating": place["rating"],
                    "cost_inr": place["cost_inr"],
                    "duration_hours": place["duration_hours"],
                    "weekly_off": place.get("weekly_off", "None")
                })
                place_index += 1
        itinerary[f"Day {day}"] = day_schedule

    return itinerary, total_available, place_index


def calculate_budget(itinerary, num_days, num_travellers, user_budget):
    """
    Calculates estimated trip expenses using basic arithmetic:
    - Entrance Fees: Sum of fees for scheduled attractions * number of travellers
    - Food Cost: Rs. 500 per person per day
    - Hotel Cost: Rs. 1,500 per room per night (2 persons per room)
    - Local Transit: Rs. 300 per person per day
    """
    single_person_entry_fee = 0
    for day_schedule in itinerary.values():
        for act in day_schedule:
            single_person_entry_fee += act["cost_inr"]

    total_entry_fees = single_person_entry_fee * num_travellers
    food_cost = 500 * num_travellers * num_days
    rooms_needed = math.ceil(num_travellers / 2)
    hotel_cost = rooms_needed * 1500 * num_days
    transit_cost = 300 * num_travellers * num_days

    total_cost = total_entry_fees + food_cost + hotel_cost + transit_cost
    remaining = user_budget - total_cost

    return {
        "entrance_fees": total_entry_fees,
        "food_cost": food_cost,
        "hotel_cost": hotel_cost,
        "transit_cost": transit_cost,
        "total_cost": total_cost,
        "user_budget": user_budget,
        "remaining_budget": remaining,
        "is_within_budget": total_cost <= user_budget
    }


def get_food_suggestions(cuisines_df, state_name, diet_choice="All"):
    """
    Finds regional dishes from the unified dataset matching destination state and diet.
    """
    filtered = cuisines_df.copy()
    if diet_choice.lower() == "vegetarian":
        filtered = filtered[filtered["diet"] == "vegetarian"]
    elif diet_choice.lower() == "non-vegetarian":
        filtered = filtered[filtered["diet"] == "non vegetarian"]

    state_matches = filtered[filtered["state"].str.lower() == state_name.strip().lower()]
    if not state_matches.empty:
        return state_matches[["name", "diet", "course", "flavor_profile", "ingredients"]].head(4).to_dict(orient="records")

    return filtered[["name", "diet", "course", "flavor_profile", "ingredients"]].head(4).to_dict(orient="records")


# --- 5. Main Streamlit Interface ---
attractions_df, cuisines_df, available_cities = load_unified_data()

# Header
st.title("✈️ AI Travel Planner")

# User Input Form
st.subheader("📋 Enter Your Travel Preferences")
with st.form("travel_form"):
    col1, col2 = st.columns(2)

    with col1:
        default_city_idx = available_cities.index("Jaipur") if "Jaipur" in available_cities else 0
        destination = st.selectbox("1. Destination City", options=available_cities, index=default_city_idx)
        trip_days = st.number_input("2. Number of Travel Days", min_value=1, max_value=15, value=3, step=1)
        total_budget = st.number_input("3. Total Trip Budget (INR ₹)", min_value=1000, max_value=500000, value=20000, step=1000)

    with col2:
        interest_list = list(INTEREST_CATEGORIES.keys())
        selected_interest = st.selectbox("4. Travel Activity / Interest", options=interest_list, index=0)
        travellers = st.number_input("5. Number of Travellers", min_value=1, max_value=20, value=2, step=1)
        diet_choice = st.selectbox("6. Dietary Preference", options=["All / Any", "Vegetarian", "Non-Vegetarian"], index=0)

    submit_button = st.form_submit_button("🚀 Generate Travel Plan", use_container_width=True)

# Generate and Display Results
if submit_button:
    # 1. Recommendation
    recommended_places, reasons = recommend_attractions(
        attractions_df=attractions_df,
        destination=destination,
        interest=selected_interest,
        budget=float(total_budget),
        travellers=int(travellers)
    )

    if recommended_places.empty:
        st.error(f"⚠️ {reasons[0]}")
    else:
        destination_state = recommended_places.iloc[0]["state"]
        st.success(f"✅ Travel plan generated for **{destination}** ({destination_state})!")

        # Recommended Attractions
        st.markdown(f"### 🏛️ Recommended Attractions in {destination}")
        display_df = recommended_places[["name", "category", "rating", "cost_inr", "duration_hours"]].copy().reset_index(drop=True)
        display_df.rename(
            columns={
                "name": "Attraction Name",
                "category": "Category",
                "rating": "Rating (⭐)",
                "cost_inr": "Entry Fee (₹)",
                "duration_hours": "Duration (hrs)"
            },
            inplace=True
        )
        st.dataframe(display_df, use_container_width=True)

        # Day-Wise Itinerary
        itinerary, total_places, scheduled_count = build_itinerary(recommended_places, int(trip_days))
        st.markdown(f"### 📅 Day-Wise Suggested Itinerary ({trip_days} Days)")

        for day_name, activities in itinerary.items():
            with st.expander(f"📍 **{day_name}** ({len(activities)} activities)", expanded=True):
                if not activities:
                    st.info("ℹ️ All curated attractions have been scheduled. Enjoy local shopping, street food, and leisure!")
                else:
                    cols = st.columns(3)
                    slot_map = {act["slot"]: act for act in activities}
                    for col, slot in zip(cols, ["Morning", "Afternoon", "Evening"]):
                        with col:
                            if slot in slot_map:
                                act = slot_map[slot]
                                fee_text = f"₹{act['cost_inr']:,.0f}" if act["cost_inr"] > 0 else "Free Entry"
                                st.markdown(f"**{slot}: {act['name']}**")
                                st.caption(f"Category: {act['category']} | ⭐ {act['rating']}")
                                st.write(f"Entry Fee: {fee_text} | Duration: ~{act['duration_hours']} hrs")
                                if act.get("weekly_off") and str(act["weekly_off"]).lower() != "none":
                                    st.caption(f"⚠️ Weekly Off: {act['weekly_off']}")
                            else:
                                st.markdown(f"**{slot}**")
                                st.caption("No additional recommended attraction available.")

        # Budget Summary
        b = calculate_budget(itinerary, int(trip_days), int(travellers), float(total_budget))
        st.markdown("### 💰 Estimated Trip Budget Summary")

        m1, m2, m3 = st.columns(3)
        with m1:
            st.metric("Total User Budget", f"₹{b['user_budget']:,.0f}")
        with m2:
            st.metric("Total Estimated Cost", f"₹{b['total_cost']:,.0f}")
        with m3:
            diff = b["remaining_budget"]
            label = "Budget Surplus" if diff >= 0 else "Budget Deficit"
            st.metric(label, f"₹{abs(diff):,.0f}", delta=f"{diff:+,.0f}")

        if b["is_within_budget"]:
            st.success(f"🎉 **Trip is Within Budget!** Estimated remaining balance: ₹{diff:,.0f}.")
        else:
            st.warning(f"⚠️ **Budget Exceeded!** Estimated deficit: ₹{abs(diff):,.0f}.")

        st.write(
            f"- **Attraction Entrance Fees:** ₹{b['entrance_fees']:,.0f} (actual dataset admission fees × {travellers} travellers)  \n"
            f"- **Estimated Food Cost:** ₹{b['food_cost']:,.0f} (₹500 / person / day)  \n"
            f"- **Estimated Hotel Stay:** ₹{b['hotel_cost']:,.0f} (₹1,500 / room / night)  \n"
            f"- **Estimated Local Transit:** ₹{b['transit_cost']:,.0f} (₹300 / person / day)"
        )

        # Matplotlib visualization
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 3.5))
        exp_labels = ["Entry Fees", "Food", "Hotel", "Transit"]
        exp_vals = [b["entrance_fees"], b["food_cost"], b["hotel_cost"], b["transit_cost"]]
        ax1.pie(exp_vals, labels=exp_labels, autopct="%1.1f%%", startangle=140, colors=["#3B82F6", "#10B981", "#F59E0B", "#8B5CF6"])
        ax1.set_title("Expense Distribution", fontweight="bold")

        comp_labels = ["Allocated Budget", "Estimated Cost"]
        comp_vals = [b["user_budget"], b["total_cost"]]
        bar_colors = ["#2563EB", "#10B981" if b["is_within_budget"] else "#EF4444"]
        bars = ax2.bar(comp_labels, comp_vals, color=bar_colors, width=0.45)
        ax2.set_ylabel("INR (₹)")
        ax2.set_title("Budget vs. Cost", fontweight="bold")
        for bar in bars:
            h = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width() / 2.0, h, f"₹{int(h):,}", ha="center", va="bottom", fontweight="bold")

        plt.tight_layout()
        st.pyplot(fig)

        # Regional Cuisine Suggestions
        food_recs = get_food_suggestions(cuisines_df, destination_state, diet_choice)
        if food_recs:
            st.markdown(f"### 🍲 Authentic Regional Food ({destination_state})")
            fcols = st.columns(len(food_recs))
            for fcol, food in zip(fcols, food_recs):
                with fcol:
                    diet_badge = "🟢 Veg" if food["diet"] == "vegetarian" else "🔴 Non-Veg"
                    st.markdown(f"**{food['name']}**")
                    st.caption(f"{diet_badge} | {food['course'].title()}")
                    st.write(f"*Ingredients:* {food['ingredients']}")
