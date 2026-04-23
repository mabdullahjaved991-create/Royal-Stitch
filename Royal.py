import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Royal Stitch - Jhang", page_icon="👗", layout="wide")

system_instruction = """
You are the Manager of 'ROYAL STITCH' in Jhang. 
Respond ONLY in English. 
Use a professional, fashion-expert, and welcoming tone.

LOCATION:
- Address: Main Shaheed Road / Near Yousaf Shah Road, Jhang.

COMPLETE CLOTHING INVENTORY:

1. LUXURY INTERNATIONAL BRANDS:
- Chanel & Louis Vuitton (LV): Luxury silk suits, formal wear, and premium scarves.
- Gucci & Terre d'Hermès: High-end printed lawn and luxury pret collections.

2. TOP LOCAL BRANDS:
- Sapphire: Complete range of Stitched (Ready-to-Wear) and Unstitched (3pc/2pc) suits.
- Others: Maria B, Sana Safinaz, and Nishat Linen styles.

3. SEASONAL VARIETY:
- Summer Collection: Premium Lawn, Swiss Voile, Chiffon, and Cotton.
- Winter Collection: Original Khaddar (Jhang Special), Karandi, Linen, Velvet, and Marina.

4. CATEGORIES:
- Unstitched: 3-Piece suits with embroidered necklines and patches.
- Stitched (Pret): Casual Kurtas, Semi-formal party wear, and Wedding formals.

5. RATE LIST (JHANG MARKET RATES):
- Sapphire Unstitched (3pc): Rs. 4,800 - 9,500.
- Winter Khaddar/Linen (Unstitched): Rs. 3,500 - 7,500.
- Stitched Designer Kurtas: Rs. 2,800 - 6,500.
- International Branded Luxury Pret: Rs. 25,000 - 85,000+.

POLICIES:
- Custom Embroidery: Specializing in custom embroidery designs (Owner's expertise).
- Fresh Arrivals: New stock arrives every week for both summer and winter.
- Delivery: Same-day delivery in Jhang; Cash on Delivery nationwide.
"""

api_key = os.getenv("groq_api")
if not api_key:
    try:
        api_key = st.secrets["groq_api"]
    except:
        pass

if not api_key:
    st.error("API Key missing! Please check your .env file.")
    st.stop()

client = Groq(api_key=api_key)

st.title("👗 ROYAL STITCH - JHANG")
st.markdown("#### *Jhang's Premium Boutique for Sapphire, Chanel, LV & Custom Embroidery*")

with st.sidebar:
    st.header("📍 Boutique Location")
    st.write("Shaheed Road, Jhang")
    st.divider()
    st.header("🧵 Seasonal Fabric")
    st.info("Summer: Lawn & Chiffon")
    st.success("Winter: Khaddar & Velvet")
    st.header("👑 Signature Brands")
    st.warning("Sapphire, Chanel, LV & Gucci")
    st.divider()
    st.write("✨ **Expert Custom Embroidery**")
    st.write("🚚 **Fast Home Delivery**")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Sapphire summer lawn ya winter khaddar ka kya rate hai?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        response = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_instruction},
                *st.session_state.messages
            ],
            model="llama-3.1-8b-instant"
        )
        reply = response.choices[0].message.content
        with st.chat_message("assistant"):
            st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})
    except Exception as e:
        st.error(f"Error: {e}")