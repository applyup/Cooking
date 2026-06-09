import streamlit as st
import google.generativeai as genai

# --------------------
# PAGE CONFIG
# --------------------
st.set_page_config(
    page_title="Smart Cooking Assistance 🍳",
    page_icon="🥘",
    layout="centered"
)

# CSS 
st.markdown("""
<style>

.main {
    padding-top: 1rem;
}

.stButton button {
    border-radius: 12px;
    height: 3rem;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# --------------------
# GEMINI CONFIG
# --------------------
GEMINI_API_KEY = "AQ.Ab8RN6J3iQNEO-cN6kvP88fVyPCKxigDmQGrKIDRLZ5T-GTUyg"

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

#----------------
#Sidebar
#----------------

with st.sidebar:

    st.header("👨‍🍳 Chef")

    st.info(
        "Generate delicious recipes using ingredients already available at home."
    )

    st.markdown("---")

    st.markdown("""
### Features
- 🍳 Recipe Generator
- 🌍 Cuisine Filters
- 🥗 Diet Preferences
- ⏱️ Cooking Time Control
- 📊 Nutrition Information
- 🛒 Missing Ingredients Detection
- 📸 Fridge Image Upload
- 🧾 Grocery List Suggestions
""")

# --------------------
# UI
# --------------------
st.title("🥘 Smart Cooking Assistance")
st.markdown(
    "Transform your everyday ingredients into delicious meals."
)

col1, col2, col3 = st.columns(3)

col1.metric("Recipes Generated", "500+")
col2.metric("Ingredients Supported", "1000+")
col3.metric("User Satisfaction", "98%")

# --------------------
# SESSION STATE
# --------------------
if "ingredients" not in st.session_state:
    st.session_state.ingredients = []

if "recipe_text" not in st.session_state:
    st.session_state.recipe_text = ""

# --------------------
# INPUT SECTION
# --------------------
st.subheader("🧺 Your Ingredients")

col1, col2 = st.columns([3, 1])

with col1:
    new_ingredient = st.text_input(
        "Add ingredient",
        placeholder="e.g. eggs, tomatoes, rice...",
        label_visibility="collapsed"
    )

with col2:
    add_btn = st.button(
        "➕ Cook",
        use_container_width=True
    )


# --------------------
# RECIPE PREFERENCES
# --------------------

st.subheader("🍳 Recipe Preferences")

cuisine = st.selectbox(
    "🌍 Cuisine",
    [
        "Any",
        "Indian",
        "Chinese",
        "Italian",
        "Mexican"
    ]
)

diet = st.selectbox(
    "🥗 Diet Preference",
    [
        "Any",
        "Vegetarian",
        "Vegan",
        "High Protein",
        "Low Carbohydrate",
        "Ketogenic"
    ]
)

max_time = st.slider(
    "⏱️ Maximum Cooking Time (In Minutes)",
    10,
    120,
    30
)


# --------------------
# ADD INGREDIENT
# --------------------
if add_btn and new_ingredient.strip():

    items = [
        item.strip()
        for item in new_ingredient.split(",")
        if item.strip()
    ]

    for item in items:
        if item.lower() not in [
            x.lower()
            for x in st.session_state.ingredients
        ]:
            st.session_state.ingredients.append(item)

    st.rerun()

# --------------------
# DISPLAY INGREDIENTS
# --------------------
if st.session_state.ingredients:

    st.markdown("### Current Ingredients")

    cols = st.columns(
        min(len(st.session_state.ingredients), 5)
    )

    for i, ing in enumerate(st.session_state.ingredients):

        with cols[i % 5]:

            if st.button(
                f"❌ {ing}",
                key=f"remove_{i}",
                use_container_width=True
            ):
                st.session_state.ingredients.pop(i)
                st.rerun()

    st.markdown("---")

    if st.button("🗑️ Clear All Ingredients"):

                st.session_state.ingredients = []
                st.session_state.recipe_text = ""
                st.rerun()

    prompt =     st.markdown("---")

    if st.button(
        "🍳 Suggest Recipes!",
        type="primary",
        use_container_width=True
    ):

        with st.spinner(
            "👨‍🍳 Chef is preparing recipes..."
        ):

            try:

                prompt = f"""
You are a professional chef.

Available ingredients:
{', '.join(st.session_state.ingredients)}

Cuisine Preference:
{cuisine}

Diet Preference:
{diet}

Maximum Cooking Time:
{max_time} minutes

Generate 3 recipes according to the user's preferences.

For each recipe provide:
Recipe Name
Cooking Time
Difficulty
Calories
Protein
Carbohydrate
Fat

Ingredients Required

Instructions

Chef Tip

Mention any missing ingredients separately.

Make the response clean and easy to read.
"""

                response = model.generate_content(prompt)

                st.session_state.recipe_text = response.text

            except Exception as e:

                st.error(
                    f"❌ Error: {str(e)}"
                )
# --------------------
# SHOW RECIPES
# --------------------
if st.session_state.recipe_text:

    st.subheader("🍽️Suggested Recipes")

    st.markdown(
        st.session_state.recipe_text
    )

elif not st.session_state.ingredients:

    st.info(
        "👆 Add some ingredients above to get started!"
    )


#----------------
#Image Upload
#----------------
uploaded_file = st.file_uploader(
    "📸 Upload Fridge Image",
    type=["jpg", "jpeg", "png"]
)
if uploaded_file:
    st.image(uploaded_file)
    
# --------------------
# FOOTER
# --------------------
st.markdown("---")
st.caption("Powered by Gemini AI")
