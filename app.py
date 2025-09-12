import streamlit as st
import os
from nltk.sentiment import SentimentIntensityAnalyzer
import nltk
nltk.download('vader_lexicon')

# ----------------------------
# Page setup
# ----------------------------
st.set_page_config(page_title="CitiZen", layout="centered")
st.title("🚀 CitiZen ")
st.write("Complete Civic Missions, Level Up Your City")

BASE_DIR = os.path.dirname(__file__)

# ----------------------------
# Section 1: Login/Home PNGs (6)
# ----------------------------
login_images = [
    os.path.join(BASE_DIR, "assets", img) for img in 
    ["Login.png", "Login1.png", "Login2.png", "Login3.png", "Login4.png", "Home.png"]
]

st.subheader("🔑 Login")
login_tabs = st.tabs([f"Page {i}" for i in range(1, 7)])
for i, tab in enumerate(login_tabs):
    with tab:
        st.image(login_images[i], use_container_width=True)

# ----------------------------
# Section 2: Chatbot PNGs (7)
# ----------------------------
chat_images = [
    os.path.join(BASE_DIR, "assets", img) for img in 
    ["chat.png", "chat1.png", "chat2.png", "chat3.png", "chat4.png", "chat5.png", "chat6.png"]
]

st.subheader("💬 Civic Chatbot 💬")
chat_tabs = st.tabs([f"Chat {i}" for i in range(7)])
for i, tab in enumerate(chat_tabs):
    with tab:
        st.image(chat_images[i], use_container_width=True)

# ----------------------------
# Section 3: Chatbot Interactive
# ----------------------------
st.subheader("💬 Civic FAQ Chatbot")
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

responses = {
    "how do i report a pothole": "You can report potholes in Davis online by visiting www.cityofdavis.org/report or call Public Works at (530) 757-5686. You’ll need the street address or nearest intersection. The city typically responds within 5-7 business days.",
    "trash not collected": "For missed trash pickup, contact Davis Waste Removal at (530) 756-3739. Have your address ready and mention which service was missed (garbage, recycling, or organics). They usually reschedule pickup within 1-2 days.",
    "streetlight not working": "You can report broken streetlights on the city’s reporting portal. Provide the pole number if possible.",
    "graffiti": "Graffiti can be reported online. Include the address and a picture if you can.",
    "noise complaint": "Noise complaints can be reported to the city’s non-emergency line or submitted online.",
    "lost pet": "Check the city’s Animal Services website or visit your local shelter. You can also file a lost pet report there.",
    "parking violation": "You can contest parking tickets online by visiting www.cityofdavis.org/parking or mail a written appeal to Davis Parking Services, 23 Russell Blvd. Include your ticket number, license plate, and reason for appeal. You have 21 days from the citation date.",
    "public safety concern": "If it’s an emergency, call 911. Otherwise, use the non-emergency police number or submit a civic concern form online.",
    "help": "I can answer FAQs like 'how do I report a pothole', 'streetlight not working', 'trash not collected', etc."
}

user_input = st.text_input("Ask CityBot a question (type 'quit' to exit):")

if user_input:
    if user_input.lower() == "quit":
        st.session_state.chat_history.append(("user", user_input))
        st.session_state.chat_history.append(("bot", "Thanks for helping improve our city! Goodbye 👋"))
    elif user_input.lower() in responses:
        st.session_state.chat_history.append(("user", user_input))
        st.session_state.chat_history.append(("bot", responses[user_input.lower()]))
    else:
        st.session_state.chat_history.append(("user", user_input))
        st.session_state.chat_history.append(
            ("bot", "Sorry, I don’t recognize that. Try asking about potholes, trash, streetlights, graffiti, noise, pets, parking, or safety issues.")
        )

for role, msg in st.session_state.chat_history:
    if role == "user":
        st.markdown(f"**You:** {msg}")
    else:
        st.markdown(f"**CityBot:** {msg}")

# ----------------------------
# Section 4: XP PNGs (2)
# ----------------------------
xp_images = [
    os.path.join(BASE_DIR, "assets", "Mission_Briefing_Pg.png"),
    os.path.join(BASE_DIR, "assets", "Mission_Selected_Pg.png")
]

st.subheader("🎯 Track Your XP!")
xp_tabs = st.tabs(["Mission Briefing", "Mission Selected"])
for i, tab in enumerate(xp_tabs):
    with tab:
        st.image(xp_images[i], use_container_width=True)

# ----------------------------
# Section 5: XP System
# ----------------------------
st.subheader("🎯 XP Progress Tracker")
if "xp" not in st.session_state:
    st.session_state.xp = 0

st.markdown("### Complete Missions:")
col1, col2 = st.columns(2)
with col1:
    if st.button("Watch Meeting Livestream ✅ (+15 XP)"):
        st.session_state.xp += 15
        st.success("Mission complete! +15 XP")
    if st.button("Speak During Public Comment ✅ (+50 XP)"):
        st.session_state.xp += 50
        st.success("Mission complete! +50 XP")

with col2:
    if st.button("Attend Meeting In Person ✅ (+30 XP)"):
        st.session_state.xp += 30
        st.success("Mission complete! +30 XP")
    
if st.button("Reset XP 🔄"):
    st.session_state.xp = 0
    st.warning("XP reset")

progress_percent = min(st.session_state.xp / 100, 1.0)
st.progress(progress_percent)
st.markdown(
    f"<h3 style='text-align:center;'>Current XP: <span style='color:#4CAF50;'>{st.session_state.xp} / 100</span></h3>",
    unsafe_allow_html=True
)

# ----------------------------
# Page setup
# ----------------------------
st.set_page_config(page_title="Civics Forum", layout="centered")
st.title("💬 Civic Forum")
st.write("See discussions and sentiment analysis for posts.")

BASE_DIR = os.path.dirname(__file__)

# ----------------------------
# Forum Figma mockup
# ----------------------------
forum_image = os.path.join(BASE_DIR, "assets", "Forum.png")  
st.image(forum_image, use_container_width=True)

# ----------------------------
# Sample forum posts
# ----------------------------
posts = [
    {
        "category": "Infrastructure",
        "title": "Streetlight Out on Russell Blvd",
        "content": "The streetlight near the Trader Joe's has been out for two weeks. It's really hard to see at night. Just me?",
        "user": "jill_banks",
        "time": "2 hours ago"
    },
    {
        "category": "Transportation",
        "title": "Bike Blocked by Construction",
        "content": "The bike lane on 3rd St is blocked by construction with no detour signs. Anyone know what's happening?",
        "user": "coffeeguy91",
        "time": "1 hour ago"
    }
]

# ----------------------------
# Sentiment Analysis on first post
# ----------------------------
sia = SentimentIntensityAnalyzer()
first_post_text = posts[0]["content"]
sentiment = sia.polarity_scores(first_post_text)

st.subheader(f"Sentiment Analysis for First Post: {posts[0]['title']}")
st.write(f"**Post:** {first_post_text}")
st.write("**Sentiment Scores:**")
st.json(sentiment)

# Determine overall sentiment
compound = sentiment['compound']
if compound >= 0.05:
    st.success("Overall Sentiment: Positive 😀")
elif compound <= -0.05:
    st.error("Overall Sentiment: Negative 😞")
else:
    st.info("Overall Sentiment: Neutral 😐")