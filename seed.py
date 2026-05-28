"""
seed.py — Data seeding script for Restaurant Review Intelligence
Registers a user → logs in → creates 5 restaurants → posts 30 reviews
Each review is automatically processed by your NLP pipeline.

Usage:
    python seed.py

Make sure your FastAPI server is running before executing.
"""

import requests
import json

# =====================================================
# CONFIG — change if your server runs elsewhere
# =====================================================

BASE_URL = "http://127.0.0.1:8000"

# =====================================================
# SEED DATA
# =====================================================

USER = {
    "name": "admin_seed",
    "email": "admin@reviewiq.com",
    "password": "Seed@1234"
}

RESTAURANTS = [
    {
        "name": "Spice Garden",
        "cuisine": "Indian",
        "location": "Chennai, Tamil Nadu",
    },
    {
        "name": "The Pizza Lab",
        "cuisine": "Italian",
        "location": "Bangalore, Karnataka",
    },
    {
        "name": "Dragon Wok",
        "cuisine": "Chinese",
        "location": "Mumbai, Maharashtra",
    },
    {
        "name": "The Burger Barn",
        "cuisine": "American",
        "location": "Delhi, NCR",
    },
    {
        "name": "Cafe Lumiere",
        "cuisine": "Continental",
        "location": "Hyderabad, Telangana",
    }
]

# 30 reviews — mix of positive, neutral, negative, and critical
# Format: (restaurant_index, rating, review_text)
REVIEWS = [
    # --- Spice Garden (index 0) ---
    (0, 5, "Absolutely amazing food! The dosas were crispy and the sambar was perfectly spiced. Best South Indian meal I've had in years."),
    (0, 5, "Loved every dish we ordered. The staff was warm and welcoming, ambience was great. Will definitely come back!"),
    (0, 4, "Good food overall. The biryani was flavorful but took a while to arrive. Service was decent."),
    (0, 2, "The food was cold when it arrived and the waiter was extremely rude when I complained. Very disappointing experience."),
    (0, 1, "Found a cockroach near our table. The food smelled stale and I felt sick afterwards. Absolutely unacceptable hygiene standards."),
    (0, 3, "Average experience. Nothing special about the food. Ambience was okay but the place was a bit noisy."),

    # --- The Pizza Lab (index 1) ---
    (1, 5, "Best pizza in town! The wood-fired crust was perfect and the toppings were super fresh. Loved the truffle pasta too."),
    (1, 5, "Incredible ambience and even better food. The margherita pizza was outstanding. Highly recommended!"),
    (1, 4, "Really good pizza and pasta. Slightly pricey but worth it for the quality. Staff was friendly and attentive."),
    (1, 3, "Decent pizza but nothing extraordinary. The pasta was a bit bland. Service was slow on a busy Saturday night."),
    (1, 1, "The pizza was undercooked and the cheese tasted spoiled. Staff completely ignored our complaints. Never coming back."),
    (1, 2, "Waited 45 minutes for our order and the food arrived cold. The manager was unhelpful and dismissive."),

    # --- Dragon Wok (index 2) ---
    (2, 5, "Fantastic dim sum! The dumplings were juicy and the noodles were perfectly cooked. Great value for money."),
    (2, 4, "Very good Chinese food. The kung pao chicken was spicy and flavourful. Would have given 5 stars but parking was difficult."),
    (2, 4, "Loved the spring rolls and fried rice. Quick service and friendly staff. Will visit again soon."),
    (2, 2, "The food was way too oily and portions were tiny for the price. Staff seemed disinterested and unhelpful."),
    (2, 1, "Got food poisoning after eating here. The chicken smelled off and the kitchen looked dirty through the open window. Reported to health authorities."),
    (2, 3, "Average food. The noodles were a bit soggy. Not bad but not great either. Service was okay."),

    # --- The Burger Barn (index 3) ---
    (3, 5, "The smash burger here is absolutely legendary! Crispy edges, juicy patty, perfect sauce. Best burger I have ever had."),
    (3, 5, "Amazing food and super friendly staff. The loaded fries were insane and the milkshake was thick and delicious!"),
    (3, 4, "Really solid burgers. The bacon cheeseburger was great. Place was a bit crowded but the food made up for it."),
    (3, 3, "Burgers were okay but not as good as the hype suggests. Bun was a bit soggy and fries were lukewarm."),
    (3, 2, "Waited over an hour for a burger. The staff was rude and unapologetic about the delay. Food was mediocre at best."),
    (3, 1, "Found a hair in my burger. When I told the staff they laughed it off. Disgusting attitude and terrible hygiene."),

    # --- Cafe Lumiere (index 4) ---
    (4, 5, "Beautiful cafe with a wonderful brunch menu. The eggs benedict were perfect and the coffee was outstanding. Love this place!"),
    (4, 5, "Stunning interiors and delicious food. The avocado toast and fresh juices were fantastic. Perfect weekend brunch spot."),
    (4, 4, "Great food and lovely atmosphere. The pancakes were fluffy and the service was attentive. Slightly expensive but worth it."),
    (4, 3, "Nice ambience but the food took too long to arrive. The croissant was a bit stale. Coffee was good though."),
    (4, 2, "Overpriced and underwhelming. The staff seemed snobbish and the portion sizes were tiny. Won't be returning."),
    (4, 1, "Terrible experience. The food was cold, the waiter spilled coffee on me and never apologised. Complete disregard for customers."),
]

# =====================================================
# HELPERS
# =====================================================

def print_step(msg):
    print(f"\n{'─'*50}")
    print(f"  {msg}")
    print(f"{'─'*50}")

def print_ok(msg):
    print(f"  ✅  {msg}")

def print_err(msg):
    print(f"  ❌  {msg}")

def print_info(msg):
    print(f"  ℹ️   {msg}")

# =====================================================
# STEP 1 — REGISTER USER
# =====================================================

def register_user():
    print_step("STEP 1 — Registering user")
    res = requests.post(
        f"{BASE_URL}/auth/register",
        json=USER
    )
    if res.status_code in (200, 201):
        print_ok(f"User '{USER['username']}' registered successfully.")
    elif res.status_code == 400:
        print_info(f"User already exists — skipping registration.")
    else:
        print_err(f"Registration failed: {res.status_code} — {res.text}")
        exit(1)

# =====================================================
# STEP 2 — LOGIN AND GET TOKEN
# =====================================================

def login():
    print_step("STEP 2 — Logging in")
    res = requests.post(
        f"{BASE_URL}/auth/login",
        data={
            "username": USER["email"],
            "password": USER["password"]
        },
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    if res.status_code == 200:
        token = res.json().get("access_token")
        print_ok(f"Logged in. Token received.")
        return token
    else:
        print_err(f"Login failed: {res.status_code} — {res.text}")
        exit(1)

# =====================================================
# STEP 3 — CREATE RESTAURANTS
# =====================================================

def create_restaurants(token):
    print_step("STEP 3 — Creating 5 restaurants")
    headers = {"Authorization": f"Bearer {token}"}
    ids = []
    for r in RESTAURANTS:
        res = requests.post(
            f"{BASE_URL}/restaurants/",
            json=r,
            headers=headers
        )
        if res.status_code in (200, 201):
            rid = res.json().get("id")
            ids.append(rid)
            print_ok(f"Created: {r['name']} (id={rid})")
        else:
            print_err(f"Failed to create {r['name']}: {res.status_code} — {res.text}")
            exit(1)
    return ids

# =====================================================
# STEP 4 — POST REVIEWS
# =====================================================

def post_reviews(token, restaurant_ids):
    print_step("STEP 4 — Posting 30 reviews (NLP pipeline running on each)")
    headers = {"Authorization": f"Bearer {token}"}
    success = 0
    failed  = 0

    for (rest_idx, rating, text) in REVIEWS:
        rid = restaurant_ids[rest_idx]
        payload = {
            "restaurant_id": rid,
            "rating": rating,
            "review_text": text
        }
        res = requests.post(
            f"{BASE_URL}/reviews/",
            json=payload,
            headers=headers
        )
        if res.status_code in (200, 201):
            data     = res.json()
            sentiment = data.get("sentiment", "—")
            severity  = data.get("severity",  "—")
            keywords  = data.get("keywords",  "—")
            print_ok(
                f"[{RESTAURANTS[rest_idx]['name']}] "
                f"rating={rating} | "
                f"sentiment={sentiment} | "
                f"severity={severity} | "
                f"keywords={keywords[:60]}..."
            )
            success += 1
        else:
            print_err(
                f"Review failed for restaurant_id={rid}: "
                f"{res.status_code} — {res.text}"
            )
            failed += 1

    print_step("SEEDING COMPLETE")
    print_ok(f"{success} reviews posted successfully.")
    if failed:
        print_err(f"{failed} reviews failed.")

# =====================================================
# MAIN
# =====================================================

if __name__ == "__main__":
    print("\n🍽️  Restaurant Review Intelligence — Data Seeder")
    print("=" * 50)
    print_info(f"Target: {BASE_URL}")
    print_info(f"Restaurants: {len(RESTAURANTS)}")
    print_info(f"Reviews: {len(REVIEWS)}")

    register_user()
    token = login()
    restaurant_ids = create_restaurants(token)
    post_reviews(token, restaurant_ids)

    print("\n✅  Your dashboard is now ready with full test data.")
    print("    Run: streamlit run dashboard.py\n")