import streamlit as st  # Web uygulaması
import pandas as pd  # Veri işlemleri
import pickle  # Model yükleme


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Insurance Claim Prediction",
    page_icon="🚘",
    layout="centered",
    initial_sidebar_state="collapsed"
)


# ==========================================
# LOAD MODEL AND DATA
# ==========================================

@st.cache_resource
def load_model():

    with open("insurance_claim_model.pkl", "rb") as file:
        return pickle.load(file)


@st.cache_data
def load_data():

    df = pd.read_csv("vehicle_data.csv")  # Araç bilgilerini yükle
    columns = pd.read_pickle("columns.pkl").tolist()  # Model sütunlarını yükle

    return df, columns


model = load_model()  # Modeli yükle
df, columns = load_data()  # Verileri yükle


# ==========================================
# CSS DESIGN
# ==========================================

st.html("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');

html, body, .stApp {
    font-family: 'Manrope', sans-serif;
}

/* BACKGROUND */

.stApp {
    background:
        radial-gradient(
            circle at 10% 15%,
            #a5f3fc 0%,
            transparent 38%
        ),
        radial-gradient(
            circle at 90% 85%,
            #b6d6ff 0%,
            transparent 45%
        ),
        linear-gradient(
            135deg,
            #e0f2fe,
            #f4faff,
            #dbeafe
        );
    background-attachment: fixed;
}

/* STREAMLIT HEADER */

[data-testid="stHeader"] {
    background: transparent;
}

/* MAIN CONTAINER */

.block-container {
    max-width: 1000px;
    padding: 30px 40px 25px 40px;
    margin-top: 30px;
    margin-bottom: 30px;
    background: rgba(255,255,255,0.95);
    border: 2px solid white;
    border-radius: 28px;
    box-shadow: 0px 20px 65px rgba(24,86,139,0.18);
}

/* VEHICLE HEADER */

.hero {
    display: grid;
    grid-template-columns: 48% 52%;
    align-items: stretch;
    min-height: 245px;
    background: linear-gradient(
        125deg,
        #062b51,
        #075985,
        #0891b2
    );
    border-radius: 23px;
    overflow: hidden;
    margin-bottom: 10px;
    box-shadow: 0px 10px 25px rgba(14,116,144,0.22);
}

.hero-content {
    display: flex;
    flex-direction: column;
    justify-content: center;
    padding: 30px;
}

.hero-badge {
    display: inline-block;
    width: fit-content;
    padding: 8px 15px;
    background: rgba(103,232,249,0.17);
    border: 1px solid rgba(103,232,249,0.40);
    border-radius: 30px;
    color: #a5f3fc;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 16px;
}

.hero-title {
    color: white;
    font-family: 'Manrope', sans-serif;
    font-size: 36px;
    font-weight: 800;
    line-height: 1.2;
    letter-spacing: -1px;
}

.hero-description {
    color: #d4f3ff;
    font-size: 15px;
    font-weight: 600;
    margin-top: 14px;
    line-height: 1.6;
}

.hero-image {
    position: relative;
    min-height: 245px;
    background-color: #075985;
    background-image:
        linear-gradient(
            90deg,
            rgba(7,89,133,0.35),
            transparent 35%
        ),
        url("https://upload.wikimedia.org/wikipedia/commons/e/e4/Togg_T10X_%28cropped%29.jpg");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
}

.vehicle-badge {
    position: absolute;
    right: 16px;
    bottom: 16px;
    padding: 8px 18px;
    background: rgba(255,255,255,0.95);
    color: #07395c;
    border-radius: 12px;
    font-size: 15px;
    font-weight: 800;
    letter-spacing: 1px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.14);
}

/* SECTION TITLES */

.section-title {
    display: flex;
    align-items: center;
    gap: 12px;
    font-family: 'Manrope', sans-serif;
    font-size: 21px;
    font-weight: 800;
    color: #0a355b;
    letter-spacing: -0.4px;
    margin-top: 10px;
    margin-bottom: 5px;
}

.section-number {
    display: flex;
    justify-content: center;
    align-items: center;
    width: 40px;
    height: 40px;
    background: linear-gradient(135deg,#0891b2,#2563eb);
    color: white;
    font-size: 16px;
    font-weight: 800;
    border-radius: 13px;
    box-shadow: 0px 5px 12px rgba(37,99,235,0.20);
}

/* INPUT LABELS */

[data-testid="stWidgetLabel"] p {
    font-family: 'Manrope', sans-serif !important;
    color: #103b60 !important;
    font-size: 16px !important;
    font-weight: 800 !important;
}

/* INPUT BOXES */

div[data-baseweb="input"] {
    min-height: 50px !important;
    background: #f1f8ff !important;
    border: 2px solid #cce3f5 !important;
    border-radius: 14px !important;
    transition: all 0.2s ease;
}

div[data-baseweb="input"]:hover {
    border-color: #38bdf8 !important;
}

div[data-baseweb="input"]:focus-within {
    border-color: #0284c7 !important;
    box-shadow: 0 0 0 4px rgba(56,189,248,0.15);
}

div[data-baseweb="input"] input {
    font-family: 'Manrope', sans-serif !important;
    color: #0c3559 !important;
    font-size: 17px !important;
    font-weight: 800 !important;
    background: transparent !important;
}

/* SELECT BOXES */

div[data-baseweb="select"] > div {
    background: #f1f8ff !important;
    border: 2px solid #cce3f5 !important;
    border-radius: 14px !important;
    min-height: 50px !important;
    color: #0c3559 !important;
    font-size: 17px !important;
    font-weight: 800 !important;
    transition: all 0.2s ease;
}

div[data-baseweb="select"] > div:hover {
    border-color: #38bdf8 !important;
}

div[data-baseweb="select"] > div > div {
    color: #0c3559 !important;
    font-weight: 800 !important;
}

/* DISABLED INPUTS */

input:disabled {
    opacity: 1 !important;
    -webkit-text-fill-color: #03698d !important;
}

/* NUMBER INPUT BUTTONS */

[data-testid="stNumberInput"] button {
    background: #dcefff !important;
    color: #0369a1 !important;
    border: none !important;
    min-width: 42px !important;
}

[data-testid="stNumberInput"] button:hover {
    background: #bae6fd !important;
    color: #075985 !important;
}

/* VEHICLE CARDS */

.info-card {
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    background: linear-gradient(
        135deg,
        #e0f2fe,
        #ecfeff
    );
    border: 1.5px solid #b6e6f7;
    border-radius: 18px;
    min-height: 100px;
    padding: 15px 8px;
    text-align: center;
    box-shadow: 0px 5px 12px rgba(14,116,144,0.06);
    transition: all 0.25s ease;
}

.info-card:hover {
    transform: translateY(-3px);
    box-shadow: 0px 8px 18px rgba(14,116,144,0.15);
}

.info-label {
    font-size: 14px;
    font-weight: 700;
    color: #27779b;
    margin-bottom: 7px;
}

.info-value {
    font-family: 'Manrope', sans-serif;
    font-size: 23px;
    font-weight: 800;
    color: #083b66;
}

/* PREDICTION BUTTON */

div.stButton > button {
    width: 100%;
    min-height: 60px;
    background: linear-gradient(
        105deg,
        #2dd4bf,
        #38bdf8,
        #60a5fa
    );
    border: 2px solid #7dd3fc;
    border-radius: 18px;
    color: #063758 !important;
    box-shadow: 0px 9px 23px rgba(14,165,233,0.30);
    transition: all 0.25s ease;
}

div.stButton > button p {
    font-family: 'Manrope', sans-serif !important;
    font-size: 20px !important;
    font-weight: 800 !important;
    color: #063758 !important;
    letter-spacing: 0.6px !important;
}

div.stButton > button:hover {
    background: linear-gradient(
        105deg,
        #5eead4,
        #22d3ee,
        #60a5fa
    );
    transform: translateY(-3px);
    border-color: #22d3ee;
    box-shadow: 0px 14px 30px rgba(14,165,233,0.38);
}

div.stButton > button:active {
    transform: scale(0.98);
}

/* GREEN RESULT */

.result-green {
    text-align: center;
    background: linear-gradient(
        120deg,
        #dcfce7,
        #a7f3d0
    );
    color: #065f46;
    border: 2px solid #34d399;
    border-radius: 20px;
    padding: 24px;
    box-shadow: 0px 8px 25px rgba(16,185,129,0.20);
}

/* RED RESULT */

.result-red {
    text-align: center;
    background: linear-gradient(
        120deg,
        #ffe4e6,
        #fecaca
    );
    color: #991b1b;
    border: 2px solid #fb7185;
    border-radius: 20px;
    padding: 24px;
    box-shadow: 0px 8px 25px rgba(239,68,68,0.18);
}

.result-title {
    font-family: 'Manrope', sans-serif;
    font-size: 25px;
    font-weight: 800;
    margin-bottom: 7px;
}

.result-text {
    font-size: 15px;
    font-weight: 600;
}

/* DIVIDER */

.divider {
    height: 2px;
    background: linear-gradient(
        90deg,
        transparent,
        #b9e2fa,
        transparent
    );
    margin: 8px 0;
}

/* FOOTER */

.footer {
    text-align: center;
    font-size: 14px;
    font-weight: 600;
    color: #476981;
    line-height: 1.9;
    margin-top: 10px;
}

.footer-name {
    color: #075985;
    font-weight: 800;
}

.disclaimer {
    text-align: center;
    font-size: 11px;
    font-weight: 500;
    color: #64748b;
    margin-top: 12px;
    line-height: 1.6;
}

.disclaimer a {
    color: #52758d;
}

/* MOBILE RESPONSIVE */

@media (max-width: 768px) {

    .block-container {
        padding: 20px;
        margin-top: 15px;
        border-radius: 22px;
    }

    .hero {
        grid-template-columns: 1fr;
    }

    .hero-content {
        padding: 25px;
    }

    .hero-title {
        font-size: 30px;
    }

    .hero-image {
        min-height: 230px;
    }

    .section-title {
        font-size: 19px;
    }

    .info-value {
        font-size: 19px;
    }

}

</style>
""")


# ==========================================
# HEADER
# ==========================================

st.html("""
<div class="hero">
    <div class="hero-content">
        <div class="hero-badge">
            MACHINE LEARNING
        </div>
        <div class="hero-title">
            Insurance<br>
            Claim Prediction
        </div>
        <div class="hero-description">
            Intelligent vehicle insurance analysis
            powered by machine learning.
        </div>
    </div>
    <div class="hero-image">
        <div class="vehicle-badge">
            TOGG T10X
        </div>
    </div>
</div>
""")


# ==========================================
# CUSTOMER INFORMATION
# ==========================================

st.html("""
<div class="section-title">
    <span class="section-number">01</span>
    Customer Information
</div>
""")


col1, col2 = st.columns(2, gap="medium")


with col1:

    customer_age = st.number_input(
        "Customer Age",
        min_value=35,
        max_value=75,
        value=44,
        step=1
    )


with col2:

    region_code = st.selectbox(
        "Region Code",
        sorted(df["region_code"].dropna().unique())
    )


col3, col4 = st.columns(2, gap="medium")


with col3:

    subscription_length = st.number_input(
        "Subscription Length",
        min_value=0.0,
        max_value=14.0,
        value=5.7,
        step=0.1,
        format="%.1f"
    )


with col4:

    # Bölge yoğunluğunu otomatik getir
    region_density = df.loc[
        df["region_code"] == region_code,
        "region_density"
    ].iloc[0]

    st.text_input(
        "Region Density",
        value=f"{int(region_density):,}",
        disabled=True
    )


# ==========================================
# VEHICLE INFORMATION
# ==========================================

st.html('<div class="divider"></div>')


st.html("""
<div class="section-title">
    <span class="section-number">02</span>
    Vehicle Information
</div>
""")


col5, col6 = st.columns(2, gap="medium")


with col5:

    vehicle_model = st.selectbox(
        "Vehicle Model",
        sorted(df["model"].dropna().unique())
    )


with col6:

    vehicle_age = st.number_input(
        "Vehicle Age",
        min_value=0.0,
        max_value=20.0,
        value=1.2,
        step=0.1,
        format="%.1f"
    )


# Seçilen araç modelinin bilgilerini getir
vehicle = df[df["model"] == vehicle_model].iloc[[0]].copy()


col7, col8 = st.columns(2, gap="medium")


with col7:

    st.text_input(
        "Fuel Type",
        value=str(vehicle["fuel_type"].iloc[0]),
        disabled=True
    )


with col8:

    st.text_input(
        "Transmission Type",
        value=str(vehicle["transmission_type"].iloc[0]),
        disabled=True
    )


# ==========================================
# VEHICLE SPECIFICATIONS
# ==========================================

engine = int(vehicle["displacement"].iloc[0])  # Motor hacmi
airbags = int(vehicle["airbags"].iloc[0])  # Hava yastığı
ncap = int(vehicle["ncap_rating"].iloc[0])  # Güvenlik puanı


st.write("")


col9, col10, col11 = st.columns(3, gap="small")


with col9:

    st.html(f"""
    <div class="info-card">
        <div class="info-label">
            Engine Capacity
        </div>
        <div class="info-value">
            {engine} cc
        </div>
    </div>
    """)


with col10:

    st.html(f"""
    <div class="info-card">
        <div class="info-label">
            Airbags
        </div>
        <div class="info-value">
            {airbags}
        </div>
    </div>
    """)


with col11:

    st.html(f"""
    <div class="info-card">
        <div class="info-label">
            NCAP Rating
        </div>
        <div class="info-value">
            {ncap} / 5
        </div>
    </div>
    """)


# ==========================================
# PREPARE INPUT DATA
# ==========================================

vehicle["customer_age"] = customer_age  # Müşteri yaşı
vehicle["region_code"] = region_code  # Bölge kodu
vehicle["region_density"] = region_density  # Bölge yoğunluğu
vehicle["subscription_length"] = subscription_length  # Sigorta süresi
vehicle["vehicle_age"] = vehicle_age  # Araç yaşı


# ==========================================
# PREDICTION BUTTON
# ==========================================

st.write("")


left, center, right = st.columns([1, 3, 1])


with center:

    predict = st.button(
        "Predict Claim  →",
        width="stretch"
    )


# ==========================================
# MODEL PREDICTION
# ==========================================

if predict:

    # Kategorik sütunları belirle
    categorical_columns = df.select_dtypes(
        include=["object", "string"]
    ).columns


    # Eğitimdeki kategorik değerleri koru
    for col in categorical_columns:

        vehicle[col] = pd.Categorical(
            vehicle[col],
            categories=sorted(df[col].dropna().unique())
        )


    # Kategorik verileri sayısallaştır
    input_data = pd.get_dummies(
        vehicle,
        drop_first=True,
        dtype=int
    )


    # Eğitimdeki sütun sırasını koru
    input_data = input_data.reindex(
        columns=columns,
        fill_value=0
    )


    # Model tahminini al
    prediction = model.predict(input_data)[0]


    # Hasar talebi yok
    if prediction == 0:

        st.html("""
        <div class="result-green">
            <div class="result-title">
                ✓ No Claim Predicted
            </div>
            <div class="result-text">
                The model predicts no insurance claim
                for the selected profile.
            </div>
        </div>
        """)


    # Hasar talebi var
    else:

        st.html("""
        <div class="result-red">
            <div class="result-title">
                ⚠ Insurance Claim Predicted
            </div>
            <div class="result-text">
                The model predicts an insurance claim
                for the selected profile.
            </div>
        </div>
        """)


# ==========================================
# FOOTER
# ==========================================

st.html("""
<div class="divider"></div>

<div class="footer">
    Gradient Boosting &nbsp; • &nbsp;
    SMOTE &nbsp; • &nbsp;
    Scikit-learn
    <br>
    Developed by
    <span class="footer-name">Önder Coşkun</span>
    | Data Scientist
</div>

<div class="disclaimer">
    Educational demonstration only.
    Actual claim detection rate: 9.47%.
    <br>
    The featured vehicle is illustrative.
    <br>
    Photo:
    <a href="https://commons.wikimedia.org/wiki/File:Togg_T10X_(cropped).jpg">
    Presidential Press Service of Azerbaijan
    </a>
    ·
    <a href="https://creativecommons.org/licenses/by/4.0/">
    CC BY 4.0
    </a>
</div>
""")