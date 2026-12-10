import streamlit as st
from pathlib import Path

# ---------------- CONFIG ----------------
st.set_page_config(page_title="ÉLORA | Ladies Boutique", page_icon="✦", layout="wide")
BASE_DIR = Path(__file__).parent
IMG_DIR = BASE_DIR / "images"

PRODUCTS = [
    {"id": 1, "name": "Royal Silk Saree", "category": "Sarees", "price": 3499, "original": 4999, "image": "royal_silk_saree.jpg", "description": "A timeless festive saree with an elegant, rich finish."},
    {"id": 2, "name": "Designer Kurti", "category": "Kurtis", "price": 1799, "original": 2499, "image": "designer_kurti.jpg", "description": "An easy-to-style kurti for everyday elegance."},
    {"id": 3, "name": "Elegant Anarkali", "category": "Dresses", "price": 2799, "original": 3999, "image": "elegant_anarkali.jpg", "description": "A graceful silhouette for celebrations and special days."},
    {"id": 4, "name": "Bridal Lehenga", "category": "Bridal", "price": 7499, "original": 9999, "image": "bridal_lehenga.jpg", "description": "A statement bridal look for unforgettable occasions."},
    {"id": 5, "name": "Traditional Salwar Suit", "category": "Ethnic Wear", "price": 2199, "original": 2999, "image": "salwar_suit.jpg", "description": "A versatile traditional set with a polished finish."},
    {"id": 6, "name": "Party Wear Dress", "category": "Western Wear", "price": 2499, "original": 3499, "image": "party_wear_dress.jpg", "description": "A standout outfit for parties and evening occasions."},
    {"id": 7, "name": "Designer Blouse", "category": "Blouses", "price": 1399, "original": 1999, "image": "designer_blouse.jpg", "description": "A refined blouse to complete your festive wardrobe."},
    {"id": 8, "name": "Chic Co-ord Set", "category": "Western Wear", "price": 1799, "original": 2499, "image": "chic_coord_set.jpg", "description": "A coordinated modern look that is effortless to wear."},
    {"id": 9, "name": "Kurti Palazzo Set", "category": "Ethnic Wear", "price": 1999, "original": 2799, "image": "kurti_palazzo.jpg", "description": "Comfort and traditional charm in one easy set."},
    {"id": 10, "name": "Casual Fashion Top", "category": "Western Wear", "price": 999, "original": 1499, "image": "casual_fashion_top.jpg", "description": "A versatile wardrobe essential for casual styling."},
]

if "cart" not in st.session_state:
    st.session_state.cart = {}  # (product_id, size) -> quantity

# ---------------- STYLES ----------------
st.markdown('''
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@400;500;600;700&display=swap');
.stApp { background:#faf7f2; color:#332820; font-family:'DM Sans',sans-serif; }
header {visibility:hidden;}
.block-container {max-width:1320px;padding-top:1rem;padding-bottom:3rem;}
h1,h2,h3 {font-family:'Playfair Display',serif!important;color:#382a23;}
.announcement {background:#382720;color:#fff;text-align:center;padding:10px 8px;letter-spacing:2px;font-size:12px;margin-bottom:20px;}
.brand {font-family:'Playfair Display',serif;font-size:30px;letter-spacing:4px;font-weight:600;color:#49352b;padding-top:3px;}
.hero {background:linear-gradient(90deg,rgba(250,242,234,.96) 0%,rgba(250,242,234,.78) 45%,rgba(250,242,234,.04) 100%),url('images/hero.jpg') center/cover;min-height:390px;border-radius:9px;padding:65px 55px;display:flex;flex-direction:column;justify-content:center;margin:18px 0 34px;}
.hero-kicker {letter-spacing:4px;font-size:12px;color:#8b604d;font-weight:700;}
.hero h1 {font-size:clamp(38px,5vw,65px);line-height:1.08;max-width:610px;margin:14px 0;color:#382a23;}
.hero p {max-width:520px;color:#66554b;font-size:16px;}
.section-head{text-align:center;margin:52px 0 24px;}
.section-head h2{font-size:38px;margin:8px 0;}
.kicker{letter-spacing:3px;color:#99705d;font-size:11px;font-weight:700;}
.offer {background:#7d4037;color:white;text-align:center;padding:34px 18px;border-radius:8px;margin:30px 0 42px;}
.offer h2{color:white!important;font-size:36px;margin:8px;}
.offer .big{font-size:42px;font-weight:700;letter-spacing:2px;}
.product-name{font-family:'Playfair Display',serif;font-size:19px;font-weight:600;margin:9px 0 2px;}
.price{font-size:20px;font-weight:700;color:#965b46;}
.old{color:#999;text-decoration:line-through;font-size:13px;margin-left:8px;}
.category-tag{font-size:10px;letter-spacing:2px;color:#99705d;text-transform:uppercase;}
.service-card{background:#fff;border:1px solid #eee5dc;border-radius:8px;padding:22px 12px;text-align:center;min-height:145px;}
.service-card h3{font-size:18px;margin:8px 0;}
.footer{background:#382720;color:#fff;text-align:center;padding:38px 15px;border-radius:8px;margin-top:55px;}
.footer h2{color:#fff!important;letter-spacing:4px;}
div.stButton>button{background:#49352b;color:white;border:1px solid #49352b;border-radius:3px;width:100%;}
div.stButton>button:hover{background:#8b5946;color:white;border-color:#8b5946;}
[data-testid="stImage"] img{border-radius:5px;}
@media(max-width:700px){.hero{padding:28px;min-height:300px}.hero h1{font-size:38px}.section-head h2{font-size:29px}}
</style>
''', unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown('<div class="announcement">✦ CHRISTMAS & NEW YEAR EDIT · FESTIVE STYLE STARTS HERE ✦</div>', unsafe_allow_html=True)
nav1, nav2, nav3 = st.columns([1.4, 3, 1])
with nav1:
    st.markdown('<div class="brand">ÉLORA.</div>', unsafe_allow_html=True)
with nav2:
    st.markdown('<div style="text-align:center;padding-top:13px;letter-spacing:1px;font-size:13px">HOME　 COLLECTION　 SERVICES　 OUR STORY</div>', unsafe_allow_html=True)
with nav3:
    st.markdown(f'<div style="text-align:right;padding-top:13px">🛍️ BAG ({sum(st.session_state.cart.values())})</div>', unsafe_allow_html=True)

# ---------------- HERO ----------------
st.markdown('''<div class="hero"><div class="hero-kicker">THE FESTIVE COLLECTION · 2026</div><h1>Style That Speaks Your Story.</h1><p>Discover timeless ethnic wear, contemporary outfits and beautiful styles for every celebration.</p></div>''', unsafe_allow_html=True)

# ---------------- OFFER ----------------
st.markdown('''<div class="offer"><div class="kicker" style="color:#f0d8c9">A LITTLE FESTIVE MAGIC</div><h2>Celebrate in Style</h2><div class="big">UP TO 40% OFF</div><p>Explore our Christmas & New Year sample sale collection.</p><small>*Demo promotion for this sample website. Replace with your actual offer and validity.</small></div>''', unsafe_allow_html=True)

# ---------------- COLLECTION ----------------
st.markdown('<div class="section-head"><div class="kicker">CURATED FOR YOU</div><h2>Our Fashion Collection</h2><p>Find a look you will love.</p></div>', unsafe_allow_html=True)
f1, f2 = st.columns([2, 1])
with f1:
    search = st.text_input("Search products", placeholder="Search sarees, dresses, kurtis...")
with f2:
    categories = ["All categories"] + sorted({p["category"] for p in PRODUCTS})
    category = st.selectbox("Filter by category", categories)
filtered = PRODUCTS
if search.strip():
    filtered = [p for p in filtered if search.lower() in p["name"].lower() or search.lower() in p["category"].lower()]
if category != "All categories":
    filtered = [p for p in filtered if p["category"] == category]

for start in range(0, len(filtered), 3):
    cols = st.columns(3, gap="large")
    for col, product in zip(cols, filtered[start:start+3]):
        with col:
            image_path = IMG_DIR / product["image"]
            if image_path.exists():
                st.image(str(image_path), use_container_width=True)
            st.markdown(f'<div class="category-tag">{product["category"]}</div><div class="product-name">{product["name"]}</div><div><span class="price">₹{product["price"]:,}</span><span class="old">₹{product["original"]:,}</span></div>', unsafe_allow_html=True)
            saving = product["original"] - product["price"]
            st.caption(f"Save ₹{saving:,} · Sample offer price")
            size = st.selectbox("Choose size", ["S", "M", "L", "XL", "XXL"], key=f"size_{product['id']}")
            if st.button("ADD TO BAG", key=f"add_{product['id']}"):
                key = (product["id"], size)
                st.session_state.cart[key] = st.session_state.cart.get(key, 0) + 1
                st.toast(f"{product['name']} added to your bag")
if not filtered:
    st.info("No matching products. Try a different search or category.")

# ---------------- CART ----------------
st.markdown('<div class="section-head"><div class="kicker">YOUR PICKS</div><h2>Shopping Bag</h2></div>', unsafe_allow_html=True)
if st.session_state.cart:
    total = 0
    for (product_id, size), qty in list(st.session_state.cart.items()):
        product = next(p for p in PRODUCTS if p["id"] == product_id)
        subtotal = product["price"] * qty
        total += subtotal
        a, b, c = st.columns([4, 1, 1])
        a.write(f"**{product['name']}** · Size {size} · Qty {qty}")
        b.write(f"₹{subtotal:,}")
        if c.button("Remove", key=f"remove_{product_id}_{size}"):
            del st.session_state.cart[(product_id, size)]
            st.rerun()
    st.divider()
    st.subheader(f"Sample total: ₹{total:,}")
    st.caption("This is a visual demo cart only. Checkout and online payments are not enabled.")
    if st.button("CLEAR SHOPPING BAG"):
        st.session_state.cart = {}
        st.rerun()
else:
    st.info("Your shopping bag is empty. Add a style you love!")

# ---------------- SERVICES ----------------
st.markdown('<div class="section-head"><div class="kicker">THE ÉLORA EXPERIENCE</div><h2>Our Services</h2></div>', unsafe_allow_html=True)
services = [("✦", "Personal Styling", "Style inspiration for your wardrobe."), ("♕", "Bridal Collection", "Looks for your most special moments."), ("❀", "Custom Designs", "A personal touch to your outfit."), ("◇", "Festive Fashion", "Celebrate every occasion in style.")]
service_cols = st.columns(4)
for col, (symbol, title, desc) in zip(service_cols, services):
    with col:
        st.markdown(f'<div class="service-card"><div style="font-size:29px;color:#9a6b58">{symbol}</div><h3>{title}</h3><p style="font-size:13px;color:#766b63">{desc}</p></div>', unsafe_allow_html=True)

# ---------------- ABOUT / FOOTER ----------------
st.markdown('<div class="section-head"><div class="kicker">OUR STORY</div><h2>Fashion Meets Elegance</h2><p style="max-width:720px;margin:auto">ÉLORA celebrates individuality through beautiful fashion. From timeless traditional outfits to modern everyday styles, discover pieces that make every moment special.</p></div>', unsafe_allow_html=True)
st.markdown('<div class="footer"><h2>ÉLORA.</h2><p>Elegance in Every Thread.</p><p>Discover · Dress · Express</p><hr style="border-color:#75645b"><small>© 2026 ÉLORA Boutique · Sample demonstration website</small></div>', unsafe_allow_html=True)
