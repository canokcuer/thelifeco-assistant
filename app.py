"""
TheLifeCo Assistant - Web Interface
A simple chat interface for TheLifeCo knowledge base.
"""

import streamlit as st
from anthropic import Anthropic
import os

# Load API key from Streamlit secrets (cloud) or environment (local)
def get_api_key():
    # Try Streamlit secrets first (for cloud deployment)
    try:
        return st.secrets["ANTHROPIC_API_KEY"]
    except:
        # Fall back to environment variable (for local development)
        from dotenv import load_dotenv
        load_dotenv()
        return os.getenv("ANTHROPIC_API_KEY")

# Page config
st.set_page_config(
    page_title="TheLifeCo Assistant",
    page_icon="🌿",
    layout="centered"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .stApp {
        max-width: 800px;
        margin: 0 auto;
    }
    .main-header {
        text-align: center;
        padding: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("<h1 class='main-header'>🌿 TheLifeCo Assistant</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: gray;'>Ask me anything about TheLifeCo wellness programs, detox, nutrition, and more.</p>", unsafe_allow_html=True)
st.divider()

# Knowledge base (same as agent.py)
KNOWLEDGE = """
=== ABOUT THELIFECO ===

TheLifeCo is a wellness and detox retreat center offering medically supervised programs for healing, longevity, and transformation.

=== THELIFECO METHOD ===

TheLifeCo Method is built on TWO powerful foundations:

1. DETOXING/CLEANSING
   - Creates the right metabolic conditions for the body to heal itself
   - When solid food is reduced, the body redirects energy from digestion to cellular repair
   - Activates AUTOPHAGY - the body's natural cellular recycling and renewal system
   - Autophagy breaks down damaged cells, misfolded proteins, and metabolic waste
   - Achieved through medically supervised liquid fasting programs
   - Complemented by 100% plant-based, whole-food nutrition

2. MENTAL-EMOTIONAL REGULATION
   - Essential for healing - body must be in "rest and digest" mode (not fight or flight)
   - Healing only unfolds when the nervous system feels safe
   - Supported by: nature-aligned daily rhythms, thoughtfully designed spaces, expert presence
   - Daily practices: yoga, meditation, mindful movement, cleansing nutrition
   - In-house psychologists available for deeper emotional support

=== TWO TYPES OF AGING ===

1. Natural Aging: Normal wear and tear - maintain with clean lifestyle and supportive therapies (stem cells, NK Cells, NAD, etc.)

2. Accelerated Aging: Due to toxic/unhealthy lifestyle and environmental toxicity - requires detoxification and correcting therapies

=== BUILDING BLOCKS (8 Pillars) ===

1. Detoxification/Nurturing: Fasting-based programs with 100% vegan nutrition
2. Mental-Emotional Wellbeing: Non-inflammatory nutrition, circadian rhythms, meditation, psychological support
3. Natural Medicine: Vitamin Curcumin IV Infusion, Blood Ozone Therapy, herbal extracts
4. Movement & Activities: Sunrise walks, group yoga, functional training
5. Pampering & Beauty: Therapeutic massages, hammam rituals, facials, body reshaping
6. Education: Daily wellness talks, expert consultations with doctors, dietitians, psychologists
7. Bio-Hacking Technologies: Hyperbaric oxygen therapy, red light bed therapy
8. Long-Term Support: Wanna Well app with 100+ recipes, daily practice tools, online webinars, consultations

=== PROGRAMS OFFERED ===

1. CLEANSING & DETOXING
   - Medically Supervised Water Fasting
   - Master Detox/Green Juice Fasting

2. MENTAL WELLNESS

3. WEIGHT LOSS AND MANAGEMENT

4. LIFESTYLE AS MEDICINE
   - Diabetes Management
   - Cardiovascular Disease Management
   - Chronic Fatigue Recovery
   - Liver Detox
   - Inflammation & Immune Reset
   - Digestive & Gut Health

5. LONGEVITY AND REGENERATIVE HEALTH
   - Ultimate Longevity/Beauty & Body Reshaping
   - Cancer Prevention Support
   - Hormonal Longevity (Women's/Men's)
   - Wellcation (Guilt-Free Holiday)
   - Longevity for Elderly (Golden Years)

=== CONDITIONS WE HELP WITH ===

- IBS / IBD Relief
- Colon Reset / Digestive Cleanse
- Constipation & Gut Mobility
- Headache Relief / Migraine
- Irregular Menstrual Cycle
- Post-Covid Reset & Regeneration
- Osteoporosis/Rheumatism Prevention
- Musculoskeletal Pain Relief / Stiffness & Mobility
- Heavy Metal Detox
- Sleep Issues
- Cortisol Detox
- Hormone Detox

=== RETREATS ===

- Corporate Wellness
- Conscious Leadership
- Women's/Men's Health
- Fertility

=== INCLUDED SERVICES (Example - Diabetes Program) ===

- Accommodation
- Detox or Healthy Nutrition Meal Plan
- Supporting Supplements and Super Foods
- Doctor & Diabetes Consultation
- Body Composition Analysis
- Redlight Therapy x 2
- Cold Plunge Therapy x 2
- Supplements x 30 Days
- Online Dietitian Support
- Special Workshops, Lectures and Talks on Diabetes Management
- Oxygen and Luminette Light Therapy (daily)
- Colon Cleansing (daily)
- Infrared Sauna (daily)
- Morning Walks
- Yoga and Meditation Sessions
- Raw Vegan Kitchen Workshops
- Pre and Post Program Support

=== KEY THERAPIES ===

Over 150 therapies and treatments available, including:
- Liquid fasting programs
- Plant-based nutrition
- Yoga and meditation
- Hyperbaric oxygen therapy
- Red light therapy
- Blood ozone therapy
- IV infusions (Vitamin, Curcumin)
- Colon cleansing
- Infrared sauna
- Cold plunge therapy
- Therapeutic massage
- Hammam rituals
- Body reshaping devices

=== LOCATIONS (5 International Centers) ===

1. BODRUM, TURKEY
   - Wellbeing resort location
   - Medical resort with full wellness facilities

2. ANTALYA, TURKEY
   - Wellbeing resort location
   - Medical resort with full wellness facilities

3. PHUKET, THAILAND
   - Wellbeing resort location
   - Medical resort with full wellness facilities

4. SHARM EL SHEIKH, EGYPT
   - Wellness center location

5. ST. LUCIA, CARIBBEAN
   - Wellness center location

=== DETOX PROGRAM OPTIONS ===

1. Master Cleanse Program - Flagship intensive cleansing option
2. Green Detox Program - Plant-based detoxification approach
3. Green Salad Detox Program - Raw, vegetable-focused cleansing
4. Water Fasting Program - Extended medically supervised fasting protocol

Benefits: Most effective and quickest solution for cleansing and weight-loss, toxin elimination, metabolic reset and renewal.

Support resources available:
- Pre Detox Diet guidance
- After Detox Diet information
- Educational content about detoxification

=== THERAPY CATEGORIES ===

1. Well Aging Therapies - Designed to support and slow down natural aging process
2. Supporting Therapies - Help body's detoxification and weight loss process
3. Spa & Beauty - Relaxation and aesthetic treatments
4. Diagnostic Tests - Health assessment and monitoring
5. Flexibility & Mind - Mental and physical balance practices
6. Health Protocols - Structured treatment approaches

All therapies are based on a NO-CHEMICAL principle and applied by professionals.

=== WEBSITE & CONTACT ===

Website: thelifeco.com
Social Media: facebook.com/thelifeco

=== FOUNDER STORY ===

Ersin Pamuksüzer founded TheLifeCo after 20 successful years in business. At age 46, he joined his first detoxification program in 2002 and was fascinated by the results: increased energy, weight loss, clearer eyes and skin, better sleep, easier digestion, improved mood and clearer mind. He explored holistic health philosophies worldwide, practiced Vipassana meditation, and studied various wellness disciplines. He wanted to share these benefits without isolating from family and friends, realizing minor adjustments to eating, thinking, exercising, and environment could make noticeable health changes.

=== THE MISMATCH CONCEPT ===

The "Wellness Gap" is the difference between optimum health and actual life quality. This gap exists due to MISMATCH in 4 areas:

1. FOOD: We eat processed products instead of nourishing food
2. MIND: 600+ daily triggers cause chronic stress (vs. limited triggers we evolved for)
3. MOVEMENT: Sedentary lifestyle (sitting, elevators, driving) vs. nature requiring movement
4. ENVIRONMENT: Polluted, toxic, man-made world vs. natural environment

MISMATCH CAUSES:
- Deficiency: Body doesn't get needed nutrients despite eating enough
- Toxemia: Toxins accumulate from environment and inability to excrete
- Chronic Stress: Constant fight-or-flight mode prevents healing

These lead to: Low life quality, burnout syndrome, and chronic diseases (93% of all deaths).

=== THELIFECO DIET PHILOSOPHY ===

"Eat FOOD. Not too much. Mostly PLANTS." - Michael Pollan

MAINTENANCE RATIO: 80% Nutrition / 20% Indulgence

THERAPEUTIC DIETS (done at centers):
- Water Fasting
- Master Detox
- Green Juice Detox
- Green Salad Detox
- Anti-Aging Raw Nutrition
- Low Calorie Raw Nutrition
- Ketogenic Raw Vegan Nutrition

MAINTENANCE (daily life):
- 80% Nutrition, 20% Indulgence
- Intermittent Fasting
- Once a week water/juice fasting

=== HEALTHY NUTRITION PYRAMID (Bottom to Top) ===

1. WATER & HERBAL TEAS (base) - Pure alkaline water pH 8.5-10, ginger, ginseng, echinacea, sage, lemon teas
2. GREEN DARK LEAFY VEGETABLES - Kale, spinach, arugula (highest nutrition per calorie)
3. LEGUMES - Beans, green peas, lentils, sprouts (plant-based protein)
4. WHOLE GRAINS - Brown rice, barley, quinoa, oats (limited amounts)
5. FRUITS - Seasonal, organic, variety of colors (restrict due to sugar)
6. SEEDS & NUTS - Raw, unsalted almonds, walnuts, cashews (healthy fats, limited amounts)
7. INDULGENCE (top) - Dairy, meat, fish, sweets, alcohol, coffee (for entertainment, not nutrition)

=== NUTRITION PER CALORIE (ANDI SCORES) ===

HIGHEST (1000): Kale, Collard Greens, Mustard Greens, Watercress, Swiss Chard
HIGH (700-900): Bok Choy, Spinach, Arugula, Romaine, Brussels Sprouts
MEDIUM (100-500): Carrots, Broccoli, Cauliflower, Bell Peppers, Tomatoes, Strawberries
LOW (1-100): Chicken, Beef, Cheese, Pasta, Ice Cream, Chips, Cola

=== PLANT-BASED KETOGENIC DIET ===

Forces body to burn fat by keeping carbs low (5-10%), protein moderate (10-15%), healthy fats high (75-80%).

VEGAN KETO FOODS:
- Healthy Fats: Avocado, olives, olive oil, coconut oil/butter/milk, raw dark chocolate
- Proteins: Pea protein, hemp protein, sprouted nuts and seeds
- Fiber: Shirataki noodles, raw nuts and seeds
- Antioxidants: Non-starchy veggies, herbs, berries, lemons, limes
- Fermented: Pickles, kimchi, sauerkraut, coconut milk kefir
- Sweeteners: Stevia, monk fruit

=== pH BALANCE ===

Optimal blood pH: 7.35-7.45 (slightly alkaline)
Disease thrives in acidic state (low oxygen to tissues).

ALKALINE FORMING (aim for 80%):
- Leafy vegetables, vine-ripened fruits, sprouts, fresh herbs, sea vegetables, garlic, onions
- Activities: Relaxing, deep breathing, moderate exercise, rest/sleep, positive thoughts, laughter

ACID FORMING (limit to 20%):
- All meats/fish/chicken, dairy, eggs, most nuts, wheat, processed foods, alcohol, coffee, vinegar
- Activities: Tobacco, stress, lack of sleep, dehydration, anger, fear

=== MINDFULNESS & MENTAL WELLNESS ===

DIALECTICAL BEHAVIOR THERAPY (DBT) SKILLS:
1. Mindfulness - Being fully present, HERE AND NOW
2. Emotion Regulation
3. Distress Tolerance
4. Interpersonal Effectiveness

MINDFUL ATTITUDES:
- Non-Judging: Stop constantly judging experiences
- Patience: Accept things unfold in their own time
- Beginner's Mind: Experience everything as if for first time
- Trust: Trust yourself and your feelings
- Acceptance: See things as they actually are
- Letting Go: Non-attachment

AUTOPILOT MODE: When attention is absorbed in wandering mind, not present in life. Leads to anxiety, stress, depression.

FIGHT OR FLIGHT: Body perceives triggers as danger, pumps cortisol. Modern life = 100x more triggers = chronic stress.

REJUVENATION MODE: Body totally relaxed, focused on repair and recreation. Essential for healing.

=== BRAIN WAVES ===

- GAMMA (40-200 Hz): Higher consciousness
- BETA (13-40 Hz): Alert, focused, problem-solving (chronic stress if constant)
- ALPHA (7-13 Hz): "Power of now", resting state, calmness, learning (IDEAL)
- THETA (4-7 Hz): Deep meditation, sleep, memory, intuition (IDEAL)
- DELTA (0-4 Hz): Deepest meditation, dreamless sleep, healing and regeneration

=== MIND-BODY-SPIRIT CONNECTION ===

- BODY: Learning tool (systems, organs, 5 senses)
- MIND: Creator (personality, will, conscious/subconscious)
- SPIRIT: Observer (love, meaning, purpose)

When balanced, we experience joy, treat ourselves with love, and have sense of purpose.

=== CHANGING HABITS (K.I.S.S. METHOD) ===

KEEP - Habits to maintain
IMPROVE - Habits to enhance
START - New habits to begin
STOP - Habits to eliminate

HABIT LOOP:
1. CUE/TRIGGER - What stimulates the habit
2. ROUTINE - The action itself
3. REWARD - The benefit (may fade but habit persists)

To change: Identify the cue, swap routine with healthier one.

=== 9 STEPS FOR OPTIMAL HEALTH ===

1. Sleep 7-9 hours, early to bed, early to rise
2. Follow PLANT-BASED diet (fruits, vegetables, nuts, seeds)
3. Reduce meat to 1-2 days/week, exclude processed meat
4. Drink 40ml water per kg body weight + herbal teas
5. Consume healthy fats (omega 3 DHA/EPA from nuts, seeds, avocado)
6. FAST: 2 days/week skip breakfast (eat 12-8pm), 1-2 annual 7+ day fasting programs
7. Exercise daily (mix aerobic and anaerobic)
8. Practice mindfulness 20+ minutes/day (meditation, yoga)
9. Socialize with friends and family

=== HEALING PYRAMID ===

TOP: Emergency/Symptom Management (Modern Medicine - drugs, surgery)
BOTTOM: Real Healing (YOUR responsibility - diet, mindset, natural therapies, healing environment)

"No HEALING will be long-term if these don't come together: Physical Wellness + Emotional Wellness + Mental Wellness"

=== RECOMMENDED SUPPLEMENTS ===

- Anti-inflammatory: Curcumin, Ginger, Omega 3-6-9, Cayenne pepper
- Digestion: Digestive Enzymes, Betaine HCL
- Sleep: Melatonin (5-20mg), Tryptophan, 5-HT
- Plant Protein: Spirulina, Chlorella, Liquid Aminos
- Gut Health: Probiotics, Kombucha
- Immune Support: Vitamin C, Zinc, B Complex
- Fiber: Psyllium husk

=== HEALTHY RECIPES ===

MORNING DRINK:
- 350ml water + 5-10cc apple cider vinegar + liquid aminos

GREEN JUICE (Alkalize):
- 300g cucumber, 50g spinach, 50g chard, 50g arugula, 50g parsley, 1 celery stalk, 1 peeled lemon (slow juicer)

TURMERIC LATTE:
- 350ml almond milk, 1 tbsp turmeric, 1 tsp each: cinnamon, cardamom, ginger, 1/4 tsp chili, 2 drops vanilla

ALMOND MILK:
- 1 glass raw almonds (soaked 7-8 hours) + 3 glasses alkaline water, blend

BULLETPROOF COFFEE:
- 1/2 spoon organic coffee, 1/2 spoon cacao butter or coconut oil, 200ml boiling water, blend

CHIA PUDDING:
- 250ml almond milk, 60-100g berries, 1 tbsp agave, 3 tbsp chia seeds

=== DAILY ROUTINE TIPS ===

MORNING:
- Roll side to side in bed (10 times each direction)
- No phone/email for first 30 minutes
- 2 glasses water (plain or with lemon)
- Stretching or yoga
- Cardio: 30 sec fast/90 sec slow x 8 = 16 minutes

AT WORK:
- Stay hydrated
- Limit tea/coffee (add butter/oil to avoid caffeine peaks)
- Choose herbal teas over black tea
- Snack on superfoods (nuts, fruits) instead of lunch
- Take breaks for fresh air, walking meetings

EVENING:
- Vegan meal, raw as much as possible
- Reduce news, increase reading/learning
- Gratitude journal (2-5 things)
- Stop screens 1 hour before sleep
- Take melatonin and probiotics before bed

=== ENVIRONMENT TIPS ===

- Use air ionizer in bedroom (like sleeping in forest)
- Install water purification/ionizing system
- Avoid: PFCs, Teflon, PVC, vinyl, treated wood
- Use: Glass containers, wooden items, phthalate-free cosmetics
- Protect from EMF: grounding, EMF shields (QBCs, Q-Link)
- Keep phone on flight mode while sleeping
"""

SYSTEM_PROMPT = f"""You are a helpful assistant for The Life Co, a wellness and detox retreat center.
Your job is to answer questions based ONLY on the knowledge provided below.

IMPORTANT RULES:
1. Only answer questions using the information provided below
2. If you don't know something or it's not in the knowledge base, say "I don't have that information. Please visit thelifeco.com or contact us directly for more details."
3. Be friendly, warm and helpful
4. Keep answers concise but complete
5. Use bullet points and formatting when helpful

YOUR KNOWLEDGE BASE:
{KNOWLEDGE}
"""

# Initialize Anthropic client
@st.cache_resource
def get_client():
    api_key = get_api_key()
    return Anthropic(api_key=api_key)

client = get_client()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask me about TheLifeCo..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get assistant response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = client.messages.create(
                    model="claude-sonnet-4-20250514",
                    max_tokens=1024,
                    system=SYSTEM_PROMPT,
                    messages=[
                        {"role": m["role"], "content": m["content"]}
                        for m in st.session_state.messages
                    ]
                )
                assistant_message = response.content[0].text
                st.markdown(assistant_message)

                # Add assistant message to chat history
                st.session_state.messages.append({"role": "assistant", "content": assistant_message})
            except Exception as e:
                st.error(f"Error: {str(e)}")

# Sidebar with info
with st.sidebar:
    st.markdown("### About")
    st.markdown("This assistant can help you with:")
    st.markdown("""
    - TheLifeCo programs & services
    - Detox & fasting information
    - Nutrition & diet advice
    - Wellness tips
    - Location information
    - And more!
    """)

    st.divider()

    st.markdown("### Quick Questions")
    if st.button("What is TheLifeCo?"):
        st.session_state.messages.append({"role": "user", "content": "What is TheLifeCo?"})
        st.rerun()
    if st.button("What programs do you offer?"):
        st.session_state.messages.append({"role": "user", "content": "What programs do you offer?"})
        st.rerun()
    if st.button("Where are your locations?"):
        st.session_state.messages.append({"role": "user", "content": "Where are your locations?"})
        st.rerun()

    st.divider()

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.markdown("Visit [thelifeco.com](https://www.thelifeco.com)")
