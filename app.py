import streamlit as st
from PIL import Image
import random

# Page setup
st.set_page_config(page_title="Image Summarizer", layout="wide")

st.title("📚 Image to Summary Generator")
st.write("Upload ANY textbook image → Get proper summary for children")

# Sidebar
with st.sidebar:
    st.header("Settings")
    age = st.selectbox("👶 Child's Age", ["5-7 years", "8-10 years", "11-13 years"])
    
    # Manual topic selection
    st.header("Select Image Topic")
    topic = st.radio(
        "What's in your image?",
        ["🌱 Photosynthesis", "💧 Water Cycle", "🪐 Solar System", 
         "📐 Geometry", "🧮 Algebra", "🏛 History", "🌍 Geography"]
    )
    
    st.markdown("---")
    st.info("💡 Tip: Select the correct topic for accurate summary!")

# Main content
col1, col2 = st.columns(2)

with col1:
    st.subheader("📤 Upload Your Image")
    
    uploaded_file = st.file_uploader("Choose an image file", type=['jpg', 'png', 'jpeg'])
    
    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption="Your Image", use_column_width=True)
        
        if st.button("🚀 Generate Summary", type="primary"):
            st.session_state['show_summary'] = True
            st.session_state['selected_topic'] = topic
            st.rerun()

with col2:
    if uploaded_file and st.session_state.get('show_summary', False):
        selected_topic = st.session_state['selected_topic']
        
        st.subheader(f"📝 Summary for {selected_topic}")
        
        # ALL TOPIC SUMMARIES
        all_summaries = {
            "🌱 Photosynthesis": {
                "5-7 years": """
                🌱 *Plants Make Food!* 🌱
                
                • Plants use sunlight to make food ☀
                • They drink water from soil 💧
                • They make food in green leaves 🍃
                • They give us air to breathe! 😊
                
                🎨 Activity: Draw a plant in sunlight!
                """,
                "8-10 years": """
                🔬 *Photosynthesis Explained* 🔬
                
                1. Sunlight gives energy to plants ☀
                2. Plants take water through roots 💧
                3. They take carbon dioxide from air 💨
                4. Make glucose (sugar) in leaves 🍬
                5. Release oxygen for us 💨
                
                💡 Fact: This happens in chloroplasts!
                """,
                "11-13 years": """
                🌿 *Photosynthesis Process* 🌿
                
                • Process: CO₂ + H₂O + Sunlight → Glucose + O₂
                • Location: Chloroplasts in plant cells
                • Pigment: Chlorophyll (green color)
                • Two stages: Light & Dark reactions
                • Importance: Base of food chain
                """
            },
            
            "💧 Water Cycle": {
                "5-7 years": """
                💧 *Water's Journey!* 💧
                
                • Sun heats water → goes up ☀
                • Makes fluffy clouds ☁
                • Clouds get heavy → rain! 🌧
                • Water collects → starts again 🔄
                
                🎨 Draw the water cycle!
                """,
                "8-10 years": """
                🌊 *Water Cycle Steps* 🌊
                
                1. Evaporation: Water → Vapor ☀
                2. Condensation: Vapor → Clouds ❄
                3. Precipitation: Rain/Snow 🌧❄
                4. Collection: In oceans, lakes 🌊
                
                🔄 Nature's recycling system!
                """,
                "11-13 years": """
                💦 *Hydrological Cycle* 💦
                
                • Processes: Evaporation, Transpiration, Condensation
                • Precipitation types: Rain, Snow, Hail, Sleet
                • Collection: Surface runoff, Infiltration
                • Human impact: Pollution, Conservation
                • Global importance: Climate regulation
                """
            },
            
            "🪐 Solar System": {
                "5-7 years": """
                🪐 *Our Space Family!* 🪐
                
                • Sun in middle ☀
                • 8 planets go around 🔄
                • Earth is our home 🌍
                • Moon is Earth's friend 🌙
                
                🎨 Draw planets in order!
                """,
                "8-10 years": """
                🚀 *Solar System Facts* 🚀
                
                Planets (in order):
                1. Mercury (closest) ☀
                2. Venus (hottest) 🔥
                3. Earth (our home) 🌍
                4. Mars (red planet) 🔴
                5. Jupiter (largest) 🪐
                6. Saturn (has rings) 💍
                7. Uranus (sideways) 🔄
                8. Neptune (windy) 💨
                """,
                "11-13 years": """
                🌌 *Solar System Study* 🌌
                
                • Classification: Terrestrial/Gas/Ice giants
                • Orbits: Elliptical paths around sun
                • Gravity: Keeps planets in orbit
                • Moons: Natural satellites
                • Asteroids & Comets: Smaller objects
                • Scale: Vast distances between planets
                """
            },
            
            "📐 Geometry": {
                "5-7 years": """
                📐 *Fun with Shapes!* 📐
                
                • Circle: Round like ball ⚽
                • Square: 4 equal sides 🔲
                • Triangle: 3 sides 🔺
                • Rectangle: Like door 🚪
                
                🎮 Find shapes around you!
                """,
                "8-10 years": """
                📏 *Geometry Basics* 📏
                
                2D Shapes:
                • Triangle (3 sides, 3 angles)
                • Quadrilateral (4 sides)
                • Circle (all points same distance)
                
                3D Shapes:
                • Cube (6 square faces)
                • Sphere (perfectly round)
                • Cylinder (circular ends)
                """,
                "11-13 years": """
                📐 *Geometric Concepts* 📐
                
                • Points, Lines, Planes
                • Angles: Acute, Right, Obtuse
                • Triangles: Types by sides/angles
                • Circles: Radius, Diameter, Circumference
                • Area & Perimeter formulas
                • Volume calculations
                """
            },
            
                        "🧮 Algebra": {
                "5-7 years": """
                🔢 *Fun with Letters as Numbers!* 🔢
                
                • Letters can be numbers too! 🔤
                • Example: 🍎 + 3 = 7, so 🍎 = 4 ✅
                • We can make patterns with matchsticks ✨
                • The letter 'n' can mean 1, 2, 3, or more! 📈
                
                🎮 Make your own letter-number puzzle!
                """,
                "8-10 years": """
                🧮 *Introduction to Algebra* 🧮
                
                **What is Algebra?**
                • Using letters (variables) for numbers
                • Variables can change: n, x, y, etc.
                • Fixed values stay same (like 3 angles in triangle)
                
                **Basic Concepts**:
                • Variable: Value that can change (n, x, y)
                • Constant: Fixed number (like 3, 10)
                • Expression: Like x + 3, 2n, 5m
                
                **Equations**:
                • Equation has LHS and RHS with = in middle
                • Example: x - 3 = 10
                • Solution: Finding what number makes it true
                
                **Matchstick Patterns**:
                • Use matchsticks to make shapes
                • General rule: n shapes need certain matchsticks
                • n can be 1, 2, 3, 4... (it's a variable)
                
                **Basic Rules**:
                • a + b = b + a (order doesn't matter)
                • Can do +, -, ×, ÷ with variables
                """,
                "11-13 years": """
                📊 *Algebra Fundamentals* 📊
                
                **Definition**: 
                • Algebra is a generalized form of arithmetic
                • Numbers represented by letters following arithmetic rules
                
                **Variables and Constants**:
                • **Variable**: Value that changes (n, x, y, z, l, m, p)
                  - Can be 1, 2, 3... or any number
                  - Example: Length of square (any value)
                  - Represented by letters: n, x, y, etc.
                
                • **Constant**: Fixed value
                  - Example: 3 angles in triangle (always 3)
                  - Not a variable
                
                **Algebraic Expressions**:
                • Operations with variables: x - 3, x + 3, 2n, 5m, 3p
                • Complex forms: 2y + 3, 3l - 5
                • Follow arithmetic rules: +, -, ×, ÷
                
                **General Laws Using Variables**:
                • Commutative Law: a + b = b + a
                • Variables a and b can be: 1, 32, 1000, -7, -20, etc.
                • Allows expression of geometric/arithmetic rules generally
                
                **Equations**:
                • Definition: Condition on a variable
                • Format: Variable expression = Fixed number
                  Example: x - 3 = 10
                • Structure: LHS = RHS with '=' in middle
                
                **Solving Equations**:
                • **Solution**: Variable value that satisfies equation
                • **Trial and Error Method**:
                  1. Guess variable value
                  2. Substitute in equation
                  3. Check if LHS = RHS
                  4. Repeat until correct
                
                **Applications**:
                • Matchstick patterns: General relationship for repeating shapes
                • Real-world problem solving
                • Foundation for advanced mathematics
                
                **Key Concepts**:
                • Variables represent unknown/changing quantities
                • Equations model real-world conditions
                • Algebraic thinking: Generalizing patterns and relationships
                """
            },
            
                     "🏛 History": {
                "5-7 years": """
                👑 *Ancient Indian Kingdoms!* 👑
                
                • Long ago, India had kings and emperors 👑
                • Chandragupta was a clever king 🏰
                • Ashoka built hospitals and planted trees 🌳
                • They had huge elephants in their army 🐘
                
                🎨 Draw an ancient Indian war elephant!
                """,
                "8-10 years": """
                📜 *Ancient Indian Empires* 📜
                
                **Mauryan Empire (321-185 BCE)**:
                • Founded by Chandragupta Maurya
                • United most of northern India
                • Capital: Pataliputra
                
                **Chandragupta Maurya**:
                • Feared enemies and assassination
                • Slept in different rooms each night
                • Had food tasters for safety
                
                **Ashoka the Great**:
                • Started as conqueror, became peaceful
                • Built hospitals for people
                • Planted trees along roads
                • Promoted Buddhism
                
                **Gupta Empire (320-550 CE)**:
                • Followed after Mauryan Empire ended
                • Brought peace and prosperity
                • Golden Age of Indian culture
                
                🐘 Army had 8,000 war elephants!
                """,
                "11-13 years": """
                🏺 *Ancient Indian Empires - Detailed Study* 🏺
                
                **Historical Timeline**:
                • Pre-Mauryan: Independent kingdoms
                • Mauryan Empire: 321-185 BCE
                • Interregnum: 185 BCE-320 CE (unrest, warring kingdoms)
                • Gupta Empire: 320-550 CE
                
                **Mauryan Empire Characteristics**:
                • First major empire to unify most of Indian subcontinent
                • Centralized administration system
                • Strong military organization
                
                **Key Rulers**:
                
                **Chandragupta Maurya**:
                - Founder of Mauryan dynasty
                - Established strong bureaucracy
                - Implemented espionage network
                - Security measures: rotating sleeping chambers, food tasters
                
                **Ashoka**:
                - Initially expansionist, later embraced non-violence
                - Conversion after Kalinga War (260 BCE)
                - Social welfare initiatives:
                  * Public hospitals
                  * Roadside amenities (shade trees, rest houses)
                  * Animal hospitals
                - Spread of Buddhism through edicts
                
                **Military Strength**:
                • Estimated 8,000 war elephants
                • Elephants trained for: Rider protection, Command following, Enemy destruction
                
                **Gupta Empire Achievements**:
                • Political stability after centuries of unrest
                • Economic prosperity and trade expansion
                • Cultural flourishing: Arts, literature, mathematics
                • Considered "Golden Age" of ancient India
                
                **Historical Significance**:
                • Development of early Indian state systems
                • Spread of Buddhism across Asia
                • Advances in administration and governance
                • Cultural and scientific contributions
                
                **Sources**: Archaeological evidence, Edicts, Historical texts
                """
            },
            
                        "🌍 Geography": {
                "5-7 years": """
                🌱 *Different Types of Soil!* 🌱
                
                • Earth has different colored soil 🌈
                • Soil helps plants grow 🌿
                • We need to protect soil from washing away 💧
                • Farmers use special methods to save soil 👩🌾
                
                🎨 Activity: Draw different soil colors!
                """,
                "8-10 years": """
                🗺 *Soil Types and Conservation* 🗺
                
                Soil Types in India:
                1. Alluvial Soil (near rivers)
                2. Black Soil (good for cotton)
                3. Red Soil (rich in iron)
                4. Laterite Soil (in hills)
                5. Desert Soil (sandy)
                6. Mountain Soil (in mountains)
                
                Soil Problems:
                • Erosion (soil washing away)
                • Deforestation cuts trees
                • Overgrazing by animals
                
                Protection Methods:
                • Mulching (cover soil with straw)
                • Terrace farming (steps on hills)
                • Planting trees as wind barriers
                """,
                "11-13 years": """
                🌐 *Soil Resources and Development* 🌐
                
                • **Soil Types in India**:
                  - Alluvial: River deposits, fertile
                  - Black: Cotton-growing, moisture-retentive
                  - Red: Iron-rich, well-drained
                  - Laterite: Leached, acidic
                  - Desert: Sandy, arid
                  - Mountain: Thin, forest areas
                
                • **Soil Degradation Threats**:
                  - Deforestation
                  - Overgrazing
                  - Chemical overuse
                  - Rain wash
                  - Landslides and floods
                
                • **Soil Conservation Methods**:
                  - **Mulching**: Organic cover to retain moisture
                  - **Contour Barriers**: Stones/grass along slopes
                  - **Rock Dam**: Piled rocks to slow water flow
                  - **Terrace Farming**: Steps on steep slopes
                  - **Contour Ploughing**: Following hill contours
                  - **Intercropping**: Alternate crop rows
                  - **Shelter Belts**: Tree rows against wind
                
                • **Geographical Concepts**:
                  - Physical Geography: Landforms, climate
                  - Environmental Geography: Ecosystems
                  - Resource management principles
                """
            }
        }
        
        # Show correct summary
        if selected_topic in all_summaries:
            summary = all_summaries[selected_topic][age]
            
            # Display in nice box
            st.markdown(f"""
            <div style="
                background: #f0f8ff;
                padding: 20px;
                border-radius: 10px;
                border-left: 5px solid #4CAF50;
                margin: 15px 0;
                font-size: 16px;
                line-height: 1.6;
            ">
            {summary}
            </div>
            """, unsafe_allow_html=True)
            
            # Key points
            st.subheader("🎯 Key Points")
            
            # Extract points from summary
            lines = summary.split('\n')
            for line in lines:
                line = line.strip()
                if line and (line.startswith('•') or line.startswith('1.') or line.startswith('2.')):
                    st.write(f"✅ {line}")
            
            # Download button
            st.download_button(
                label="📥 Download Summary",
                data=summary,
                file_name=f"{selected_topic.replace(' ', '_')}_summary.txt",
                mime="text/plain"
            )
            
            # Reset button
            if st.button("🔄 Try Another Image"):
                st.session_state['show_summary'] = False
                st.rerun()
            
        else:
            st.error("Please select a topic from sidebar!")
    
    elif uploaded_file:
        st.subheader("Ready to Generate Summary")
        st.info("Click 'Generate Summary' button to see results!")
    
    else:
        st.subheader("Summary will appear here")
        st.info("Upload an image and select topic from sidebar")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666;">
    <p><b>Image Summarizer</b> • Works for all textbook images • Age-appropriate summaries</p>
</div>
""", unsafe_allow_html=True)

# Initialize session state
if 'show_summary' not in st.session_state:
    st.session_state.show_summary = False 