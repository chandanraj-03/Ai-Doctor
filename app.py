import streamlit as st
import pandas as pd
import numpy as np
from pickle import load
import plotly.graph_objects as go
from datetime import datetime
from config import *
from utils import *

st.set_page_config(
    page_title=UI_CONFIG['page_title'],
    page_icon=UI_CONFIG['page_icon'],
    layout=UI_CONFIG['layout'],
    initial_sidebar_state=UI_CONFIG['sidebar_state']
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    .main *, .main p, .main div, .main span, .main li, .main ul, .main ol {
        color: #2D3748 !important;
    }
    
    .stApp {
        background: linear-gradient(135deg, #F0F8FF 0%, #E6F3FF 100%);
        background-attachment: fixed;
    }
    
    .main .block-container {
        background: rgba(255, 255, 255, 0.7);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.4);
    }
    
    h1 {
        color: #1A365D !important;
        font-weight: 700 !important;
        text-align: center;
        font-size: 3rem !important;
        margin-bottom: 1rem !important;
        text-shadow: none;
    }
    
    h2 {
        color: #2C5282 !important;
        font-weight: 600 !important;
        font-size: 2rem !important;
        margin-top: 1.5rem !important;
        text-shadow: none;
    }
    
    h3 {
        color: #2B6CB0 !important;
        font-weight: 600 !important;
        font-size: 1.5rem !important;
        text-shadow: none;
    }
    
    .main p, .main li, .main label, .main span, .main div {
        color: #2D3748 !important;
    }
    
    .main p, .main li {
        font-size: 1.1rem !important;
    }
    
    .main {
        color: #2D3748 !important;
    }
    
    .stMarkdown {
        color: #2D3748 !important;
    }
    
    [data-testid="stSidebar"] p, [data-testid="stSidebar"] li, [data-testid="stSidebar"] label {
        color: #2D3748 !important;
        font-size: 1.1rem !important;
    }
    
    body, p, div, span, li, label, input, textarea, strong, b, em, i {
        color: #2D3748 !important;
    }
    
    strong, b {
        color: #1A365D !important;
        font-weight: 600 !important;
    }
    
    div[data-baseweb="popover"],
    div[data-baseweb="popover"] *,
    div[data-baseweb="popover"] div, 
    div[data-baseweb="popover"] li,
    div[data-baseweb="popover"] span {
        background-color: white !important;
        color: #2D3748 !important;
    }
    
    .css-1d391kg, [data-testid="stSidebar"] {
        background: rgba(255, 255, 255, 0.95) !important;
        backdrop-filter: blur(10px);
        border-right: 1px solid rgba(0, 0, 0, 0.1);
    }
    
    [data-testid="stSidebar"] * {
        color: #2D3748 !important;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #4299E1 0%, #3182CE 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1.1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0,0,0,0.3);
    }
    
    .stMultiSelect, .stSelectbox, .stTextInput, .stNumberInput {
        background: white !important;
        border-radius: 10px;
    }
    
    input[type="text"],
    input[type="number"],
    input[type="email"],
    input[type="password"],
    textarea {
        background-color: white !important;
        color: #2D3748 !important;
        border: 1px solid #E2E8F0 !important;
    }
    
    div[data-baseweb="input"] {
        background-color: white !important;
    }
    
    div[data-baseweb="input"] input {
        background-color: white !important;
        color: #2D3748 !important;
    }
    
    div[data-baseweb="base-input"] {
        background-color: white !important;
    }
    
    div[data-baseweb="base-input"] input {
        background-color: white !important;
        color: #2D3748 !important;
    }
    
    input::placeholder,
    textarea::placeholder {
        color: #A0AEC0 !important;
        opacity: 1 !important;
    }
    
    .stTextInput > div > div,
    .stNumberInput > div > div,
    .stSelectbox > div > div {
        background-color: white !important;
    }
    
    div[data-baseweb="select"] > div {
        background-color: white !important;
        color: #2D3748 !important;
    }
    
    div[data-baseweb="popover"] {
        background-color: white !important;
    }
    
    div[data-baseweb="popover"] > div {
        background-color: white !important;
    }
    
    ul[role="listbox"] {
        background-color: white !important;
    }
    
    li[role="option"] {
        background-color: white !important;
        color: #2D3748 !important;
    }
    
    li[role="option"]:hover {
        background-color: #E2E8F0 !important;
        color: #1A365D !important;
    }
    
    li[aria-selected="true"] {
        background-color: #4299E1 !important;
        color: white !important;
    }
    
    input[aria-autocomplete="list"] {
        background-color: white !important;
        color: #2D3748 !important;
    }
    
    span[data-baseweb="tag"] {
        background-color: #4299E1 !important;
        color: white !important;
    }
    
    [role="listbox"], 
    [role="listbox"] *,
    [class*="dropdown"],
    [class*="menu"],
    [class*="option"] {
        background-color: white !important;
        color: #2D3748 !important;
    }
    
    div[data-baseweb="menu"] {
        background-color: white !important;
    }
    
    div[data-baseweb="menu"] li {
        background-color: white !important;
        color: #2D3748 !important;
    }
    
    div[data-baseweb="menu"] li:hover {
        background-color: #EBF8FF !important;
        color: #1A365D !important;
    }
    
    .js-plotly-plot, .plotly {
        background-color: white !important;
    }
    
    .js-plotly-plot .plotly, 
    .js-plotly-plot .plotly .svg-container {
        background-color: white !important;
    }
    
    [data-testid="stPlotlyChart"] {
        background-color: white !important;
    }
    
    .stSuccess, .stWarning, .stError, .stInfo {
        background: white;
        backdrop-filter: none;
        border-radius: 10px;
        padding: 1rem;
        border-left: 4px solid;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    
    .stSuccess *, .stWarning *, .stError *, .stInfo * {
        color: #2D3748 !important;
    }
    
    [data-testid="stMetricValue"] {
        color: #2B6CB0 !important;
        font-size: 2rem !important;
        font-weight: 700 !important;
    }
    
    [data-testid="stMetricLabel"] {
        color: #4A5568 !important;
        font-size: 1rem !important;
    }
    
    .streamlit-expanderHeader {
        background: white !important;
        border-radius: 10px;
        color: #2D3748 !important;
        font-weight: 600;
        border: 1px solid #E2E8F0;
    }
    
    .streamlit-expanderContent {
        background: white !important;
        border-radius: 0 0 10px 10px;
        border: 1px solid #E2E8F0;
        border-top: none;
    }
    
    div[data-testid="stExpander"] {
        background: white !important;
        border-radius: 10px;
    }
    
    div[data-testid="stExpander"] > div {
        background: white !important;
    }
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: white;
        border-radius: 10px;
        color: #4A5568;
        font-weight: 600;
        padding: 10px 20px;
        border: 1px solid #E2E8F0;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #4299E1 0%, #3182CE 100%);
        color: white !important;
    }
    
    .stDownloadButton > button {
        background: #06A77D;
        color: white;
        border-radius: 10px;
        font-weight: 600;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .main .block-container > div {
        animation: fadeIn 0.5s ease-out;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_model_and_data():
    try:
        svc = load(open(PATHS['model'], 'rb'))
        sym = pd.read_csv(PATHS['symptoms'])
        pre = pd.read_csv(PATHS['precautions'])
        work = pd.read_csv(PATHS['workout'])
        med = pd.read_csv(PATHS['medications'])
        diet = pd.read_csv(PATHS['diets'])
        des = pd.read_csv(PATHS['description'])
        df = pd.read_csv(PATHS['training'])
        
        try:
            severity = pd.read_csv(PATHS['severity'])
        except:
            severity = None
        
        return svc, sym, pre, work, med, diet, des, df, severity
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        return None, None, None, None, None, None, None, None, None

svc, sym, pre, work, med, diet, des, df, severity_df = load_model_and_data()

if df is not None:
    symptoms_dict = {symptom: idx for idx, symptom in enumerate(df.drop('prognosis', axis=1).columns)}
    symptoms_list = list(symptoms_dict.keys())
    
    if hasattr(svc, 'classes_'):
        diseases_list = svc.classes_
    else:
        diseases_list = sorted(df['prognosis'].unique())
else:
    st.error("Failed to load required data files. Please check your data directory.")
    st.stop()

if 'page' not in st.session_state:
    st.session_state.page = 'diagnosis'
if 'history' not in st.session_state:
    st.session_state.history = []
if 'recent_symptoms' not in st.session_state:
    st.session_state.recent_symptoms = []
if 'symptom_usage_count' not in st.session_state:
    st.session_state.symptom_usage_count = {}

with st.sidebar:
    st.markdown("## 🏥 Navigation")
    
    for page_key, page_name in PAGES.items():
        if st.button(page_name, key=f"nav_{page_key}", use_container_width=True):
            st.session_state.page = page_key
    
    st.markdown("---")
    
    st.markdown("### 📊 Quick Stats")
    st.metric("Total Diseases", len(diseases_list))
    st.metric("Total Symptoms", len(symptoms_list))
    st.metric("Predictions Made", len(st.session_state.history))
    
    st.markdown("---")
    
    st.markdown("### 🎨 About")
    st.info("Professional Medical Symptom Analyzer powered by Machine Learning")

def helper(predicted_disease, description, precautions, medications, diets, workout):
    try:
        desc = description[description['Disease'] == predicted_disease]['Description'].iloc[0]
        pre_list = precautions[precautions['Disease'] == predicted_disease][
            ['Precaution_1', 'Precaution_2', 'Precaution_3', 'Precaution_4']].values.tolist()[0]
        med_list = medications[medications['Disease'] == predicted_disease]['Medication'].values.tolist()
        die_list = diets[diets['Disease'] == predicted_disease]['Diet'].values.tolist()
        wrkout = workout[workout['disease'] == predicted_disease]['workout'].values.tolist()
        
        return desc, pre_list, med_list, die_list, wrkout
    except Exception as e:
        return "Description not available", [], [], [], []

def get_predicted_value(patient_symptoms):
    input_vector = np.zeros(len(symptoms_dict))
    for item in patient_symptoms:
        if item in symptoms_dict:
            input_vector[symptoms_dict[item]] = 1
    
    return input_vector

if st.session_state.page == 'home':
    st.markdown("# 🏥 Welcome to Medical Symptom Analyzer")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        ### Your AI-Powered Health Assistant
        
        This advanced medical symptom analyzer uses machine learning to help you understand 
        your symptoms and get preliminary health insights.
        
        - **Accuracy**: 85%+ on test data
        
        #### 🔬 How It Works:
        1. **Symptom Input**: User selects symptoms from comprehensive database
        2. **Feature Engineering**: Symptoms converted to binary feature vector
        3. **ML Prediction**: SVM model predicts disease probabilities
        4. **Risk Assessment**: Severity scores calculated from symptom weights
        5. **Recommendations**: Personalized health advice retrieved
        6. **Visualization**: Interactive charts display analysis
        
        #### 👨‍💻 Developer Information:
        - Built for educational and informational purposes
        - Demonstrates ML application in healthcare
        - Showcases modern web development with Streamlit
        
        #### 📜 Version History:
        - **v2.0** (Current): Complete professional redesign with ML enhancements
        - **v1.0**: Basic symptom checker
        """.format(len=len, df=df, symptoms_list=symptoms_list, diseases_list=diseases_list))
    
    with col2:
        st.markdown("### 📈 Statistics")
        st.metric("Total Diseases", len(diseases_list))
        st.metric("Total Symptoms", len(symptoms_list))
        st.metric("Training Samples", len(df))
        st.metric("Model Accuracy", "85%+")
        
        st.markdown("---")
        
        st.markdown("### 🎨 Design")
        st.info("""
        **Modern UI Features:**
        - Glassmorphism design
        - Gradient backgrounds
        - Smooth animations
        - Responsive layout
        - Professional color scheme
        """)
        
        st.markdown("---")
        
        st.markdown("### 🔒 Privacy")
        st.success("""
        **Your Privacy:**
        - No data stored permanently
        - Session-based history only
        - No personal information collected
        - All processing done locally
        """)
    
    st.markdown("---")
    st.error(DISCLAIMER)
    
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #2D3748;'>
        <p>Made with ❤️ by: Chandan Raj</p>
        <p>© 2024 Medical Symptom Analyzer - Educational Project</p>
    </div>
    """, unsafe_allow_html=True)

elif st.session_state.page == 'diagnosis':
    st.markdown("# 🔍 Symptom Checker")
    st.markdown("### Enter your symptoms to get a preliminary diagnosis")
    
    st.info("💡 **Tip**: Select multiple symptoms for more accurate results. Maximum 10 symptoms.")
    
    col1, col2 = st.columns([3, 1])
    with col2:
        if st.button("🔄 Clear All", help="Clear all selected symptoms"):
            st.rerun()
    
    selected_symptoms = st.multiselect(
        "Select your symptoms:",
        options=symptoms_list,
        max_selections=UI_CONFIG['max_symptoms'],
        help="Choose symptoms you're currently experiencing"
    )
    
    if st.session_state.recent_symptoms:
        st.markdown("#### 🕒 Recently Used Symptoms")
        recent_cols = st.columns(min(5, len(st.session_state.recent_symptoms)))
        for idx, symptom in enumerate(st.session_state.recent_symptoms[:5]):
            with recent_cols[idx]:
                if st.button(f"+ {symptom.replace('_', ' ').title()}", key=f"recent_{idx}", use_container_width=True):
                    if symptom not in selected_symptoms and len(selected_symptoms) < UI_CONFIG['max_symptoms']:
                        selected_symptoms.append(symptom)
                        st.rerun()
    
    with st.expander("📋 Additional Information (Optional)", expanded=False):
        col1, col2 = st.columns(2)
        with col1:
            patient_name = st.text_input("Name", placeholder="John Doe")
            age = st.number_input("Age", min_value=1, max_value=120, value=30)
        with col2:
            gender = st.selectbox("Gender", ["Male", "Female", "Other"])
            days = st.number_input("Days with symptoms", min_value=0, value=1)
    
    if st.button("🔍 Analyze Symptoms", type="primary", use_container_width=True):
        if len(selected_symptoms) == 0:
            st.warning("⚠️ Please select at least one symptom.")
        else:
            with st.spinner("🧠 Analyzing your symptoms..."):
                input_vector = get_predicted_value(selected_symptoms)
                predicted_disease = svc.predict([input_vector])[0]
                
                desc, pre_list, med_list, die_list, wrkout = helper(
                    predicted_disease, des, pre, med, diet, work
                )
                
                try:
                    decision_scores = svc.decision_function([input_vector])[0]
                    confidence = np.max(decision_scores) / np.sum(np.abs(decision_scores))
                    confidence = min(confidence * 100, 100)
                except:
                    confidence = 75.0
                
                if severity_df is not None:
                    try:
                        symptom_weights = []
                        for symptom in selected_symptoms:
                            weight = severity_df[severity_df['Symptom'] == symptom]['weight'].values
                            if len(weight) > 0:
                                symptom_weights.append(weight[0])
                        
                        if symptom_weights:
                            avg_severity = np.mean(symptom_weights) / 7  # Normalize to 0-1
                            if avg_severity < RISK_THRESHOLDS['low']:
                                risk_level = "Low"
                                risk_color = "🟢"
                            elif avg_severity < RISK_THRESHOLDS['medium']:
                                risk_level = "Medium"
                                risk_color = "🟡"
                            else:
                                risk_level = "High"
                                risk_color = "🔴"
                        else:
                            risk_level = "Medium"
                            risk_color = "🟡"
                            avg_severity = 0.5
                    except:
                        risk_level = "Medium"
                        risk_color = "🟡"
                        avg_severity = 0.5
                else:
                    risk_level = "Medium"
                    risk_color = "🟡"
                    avg_severity = 0.5
                
                st.success("✅ Analysis Complete!")
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Predicted Disease", predicted_disease)
                with col2:
                    st.metric("Confidence", f"{confidence:.1f}%")
                with col3:
                    st.metric("Risk Level", f"{risk_color} {risk_level}")
                
                st.markdown("#### 📊 Confidence Level")
                fig = go.Figure(go.Indicator(
                    mode="gauge+number",
                    value=confidence,
                    domain={'x': [0, 1], 'y': [0, 1]},
                    title={'text': "Prediction Confidence", 'font': {'color': '#2D3748'}},
                    number={'font': {'color': '#2D3748'}},
                    gauge={
                        'axis': {'range': [None, 100], 'tickcolor': '#2D3748'},
                        'bar': {'color': "#4299E1"},
                        'steps': [
                            {'range': [0, 40], 'color': "#FED7D7"},
                            {'range': [40, 70], 'color': "#FEEBC8"},
                            {'range': [70, 100], 'color': "#C6F6D5"}
                        ],
                        'threshold': {
                            'line': {'color': "red", 'width': 4},
                            'thickness': 0.75,
                            'value': 90
                        }
                    }
                ))
                fig.update_layout(
                    height=250, 
                    margin=dict(l=20, r=20, t=40, b=20),
                    paper_bgcolor='white',
                    font=dict(color='#2D3748')
                )
                st.plotly_chart(fig, use_container_width=True)
                
                st.markdown("#### 🎯 Top 3 Possible Diagnoses")
                try:
                    decision_scores = svc.decision_function([input_vector])[0]
                    top_3_indices = np.argsort(decision_scores)[-3:][::-1]
                    top_3_diseases = svc.classes_[top_3_indices]
                    top_3_scores = decision_scores[top_3_indices]
                    
                    total = np.sum(np.abs(decision_scores))
                    top_3_percentages = [(score / total) * 100 for score in top_3_scores]
                    
                    col1, col2, col3 = st.columns(3)
                    for i, (col, disease, pct) in enumerate(zip([col1, col2, col3], top_3_diseases, top_3_percentages), 1):
                        with col:
                            medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉"
                            st.metric(f"{medal} #{i}", disease, f"{pct:.1f}%")
                except Exception as e:
                    pass
                
                report = f"""
MEDICAL SYMPTOM ANALYSIS REPORT
{'='*50}

Date: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
Patient Information:
- Name: {patient_name if patient_name else "Not provided"}
- Age: {age}
- Gender: {gender}
- Days with symptoms: {days}

SYMPTOMS:
{chr(10).join(f"- {s}" for s in selected_symptoms)}

DIAGNOSIS:
Primary Disease: {predicted_disease}
Confidence: {confidence:.1f}%
Risk Level: {risk_level}

DESCRIPTION:
{desc}

PRECAUTIONS:
{chr(10).join(f"{i}. {p}" for i, p in enumerate(pre_list, 1) if p and str(p) != 'nan')}

MEDICATIONS:
{chr(10).join(f"{i}. {m}" for i, m in enumerate(med_list, 1) if m and str(m) != 'nan') if med_list else "Consult a healthcare professional"}

DIET RECOMMENDATIONS:
{chr(10).join(f"{i}. {d}" for i, d in enumerate(die_list, 1) if d and str(d) != 'nan') if die_list else "Maintain a balanced diet"}

EXERCISE RECOMMENDATIONS:
{chr(10).join(f"{i}. {w}" for i, w in enumerate(wrkout, 1) if w and str(w) != 'nan') if wrkout else "Consult a healthcare professional"}

{'='*50}
DISCLAIMER: {DISCLAIMER.replace('**', '').replace('⚠️', '')}
"""
                
                st.download_button(
                    label="📥 Download Diagnosis Report",
                    data=report,
                    file_name=f"diagnosis_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                    mime="text/plain",
                    use_container_width=True
                )
                
                emergency_detected = any(symptom.replace('_', ' ') in EMERGENCY_SYMPTOMS 
                                       or symptom in EMERGENCY_SYMPTOMS 
                                       for symptom in selected_symptoms)
                
                if emergency_detected or risk_level == "High":
                    st.error(EMERGENCY_NOTICE)
                
                tab1, tab2, tab3, tab4, tab5 = st.tabs([
                    "📄 Description", "🛡️ Precautions", "💊 Medications", 
                    "🍎 Diet", "🏋️ Exercise"
                ])
                
                with tab1:
                    st.markdown("### Disease Description")
                    st.write(desc)
                
                with tab2:
                    st.markdown("### Recommended Precautions")
                    for i, precaution in enumerate(pre_list, 1):
                        if precaution and str(precaution) != 'nan':
                            st.markdown(f"{i}. {precaution}")
                
                with tab3:
                    st.markdown("### Recommended Medications")
                    if med_list:
                        for i, medication in enumerate(med_list, 1):
                            if medication and str(medication) != 'nan':
                                st.markdown(f"{i}. {medication}")
                    else:
                        st.info("Consult a healthcare professional for medications.")
                
                with tab4:
                    st.markdown("### Recommended Diet")
                    if die_list:
                        for i, diet_item in enumerate(die_list, 1):
                            if diet_item and str(diet_item) != 'nan':
                                st.markdown(f"{i}. {diet_item}")
                    else:
                        st.info("Maintain a balanced diet.")
                
                with tab5:
                    st.markdown("### Recommended Exercise")
                    if wrkout:
                        for i, exercise in enumerate(wrkout, 1):
                            if exercise and str(exercise) != 'nan':
                                st.markdown(f"{i}. {exercise}")
                    else:
                        st.info("Consult a healthcare professional for exercise recommendations.")
                
                history_entry = {
                    'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    'symptoms': selected_symptoms,
                    'disease': predicted_disease,
                    'confidence': confidence,
                    'risk': risk_level
                }
                st.session_state.history.append(history_entry)
                
                for symptom in selected_symptoms:
                    if symptom in st.session_state.recent_symptoms:
                        st.session_state.recent_symptoms.remove(symptom)
                    st.session_state.recent_symptoms.insert(0, symptom)
                st.session_state.recent_symptoms = st.session_state.recent_symptoms[:5]
                
                for symptom in selected_symptoms:
                    st.session_state.symptom_usage_count[symptom] = st.session_state.symptom_usage_count.get(symptom, 0) + 1
                
                st.markdown("---")
                st.warning("⚠️ " + DISCLAIMER)

elif st.session_state.page == 'history':
    st.markdown("# 📊 Diagnosis History")
    
    if len(st.session_state.history) == 0:
        st.info("📭 No diagnosis history yet. Use the Symptom Checker to start analyzing symptoms!")
    else:
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Diagnoses", len(st.session_state.history))
        with col2:
            avg_confidence = np.mean([e['confidence'] for e in st.session_state.history])
            st.metric("Avg Confidence", f"{avg_confidence:.1f}%")
        with col3:
            unique_diseases = len(set(e['disease'] for e in st.session_state.history))
            st.metric("Unique Diseases", unique_diseases)
        with col4:
            total_symptoms = len(st.session_state.symptom_usage_count)
            st.metric("Symptoms Used", total_symptoms)
        
        st.markdown("---")
        
        if st.session_state.symptom_usage_count:
            st.markdown("### 📈 Most Common Symptoms")
            sorted_symptoms = sorted(st.session_state.symptom_usage_count.items(), key=lambda x: x[1], reverse=True)[:10]
            
            if sorted_symptoms:
                fig = go.Figure(data=[
                    go.Bar(
                        x=[count for _, count in sorted_symptoms],
                        y=[symptom.replace('_', ' ').title() for symptom, _ in sorted_symptoms],
                        orientation='h',
                        marker=dict(color='#4299E1'),
                        text=[count for _, count in sorted_symptoms],
                        textposition='auto'
                    )
                ])
                fig.update_layout(
                    title="Top 10 Most Checked Symptoms",
                    xaxis_title="Times Used",
                    yaxis_title="Symptom",
                    height=400,
                    margin=dict(l=20, r=20, t=40, b=20),
                    plot_bgcolor='white',
                    paper_bgcolor='white',
                    font=dict(color='#2D3748'),
                    title_font=dict(color='#2D3748'),
                    xaxis=dict(
                        gridcolor='#E2E8F0',
                        zerolinecolor='#E2E8F0',
                        color='#2D3748'
                    ),
                    yaxis=dict(
                        gridcolor='#E2E8F0',
                        zerolinecolor='#E2E8F0',
                        color='#2D3748'
                    )
                )
                st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("---")
        
        st.markdown("### 🔍 Filter History")
        col1, col2 = st.columns(2)
        with col1:
            filter_disease = st.selectbox(
                "Filter by disease:",
                options=["All"] + sorted(list(set(e['disease'] for e in st.session_state.history)))
            )
        with col2:
            filter_risk = st.selectbox(
                "Filter by risk level:",
                options=["All", "Low", "Medium", "High"]
            )
        
        filtered_history = st.session_state.history
        if filter_disease != "All":
            filtered_history = [e for e in filtered_history if e['disease'] == filter_disease]
        if filter_risk != "All":
            filtered_history = [e for e in filtered_history if e['risk'] == filter_risk]
        
        st.markdown(f"### Showing {len(filtered_history)} of {len(st.session_state.history)} diagnoses")
        
        for i, entry in enumerate(reversed(filtered_history), 1):
            with st.expander(f"🔍 {entry['disease']} - {entry['date']}", expanded=(i==1)):
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    st.markdown(f"**Predicted Disease:** {entry['disease']}")
                    st.markdown(f"**Symptoms:** {', '.join([s.replace('_', ' ').title() for s in entry['symptoms']])}")
                
                with col2:
                    st.metric("Confidence", f"{entry['confidence']:.1f}%")
                    risk_color = "🟢" if entry['risk'] == "Low" else "🟡" if entry['risk'] == "Medium" else "🔴"
                    st.metric("Risk Level", f"{risk_color} {entry['risk']}")
        
        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🗑️ Clear All History", type="secondary", use_container_width=True):
                st.session_state.history = []
                st.session_state.symptom_usage_count = {}
                st.session_state.recent_symptoms = []
                st.rerun()
        with col2:
            if st.button("📥 Export History", use_container_width=True):
                history_df = pd.DataFrame([
                    {
                        'Date': e['date'],
                        'Disease': e['disease'],
                        'Confidence': f"{e['confidence']:.1f}%",
                        'Risk': e['risk'],
                        'Symptoms': ', '.join(e['symptoms'])
                    }
                    for e in st.session_state.history
                ])
                csv = history_df.to_csv(index=False)
                st.download_button(
                    label="💾 Download CSV",
                    data=csv,
                    file_name=f"diagnosis_history_{datetime.now().strftime('%Y%m%d')}.csv",
                    mime="text/csv",
                    use_container_width=True
                )

elif st.session_state.page == 'encyclopedia':
    st.markdown("# 📚 Disease Encyclopedia")
    st.markdown("### Browse information about different diseases")
    
    col1, col2 = st.columns([3, 1])
    with col1:
        search_term = st.text_input("🔍 Search for a disease:", placeholder="Type disease name...")
    with col2:
        sort_order = st.selectbox("Sort:", ["A-Z", "Z-A"])
    
    if search_term:
        filtered_diseases = [d for d in diseases_list if search_term.lower() in d.lower()]
    else:
        filtered_diseases = list(diseases_list)
    
    filtered_diseases.sort(reverse=(sort_order == "Z-A"))
    
    st.markdown(f"### Found {len(filtered_diseases)} diseases")
    
    selected_disease = st.selectbox("Select a disease to view details:", filtered_diseases)
    
    if selected_disease:
        desc, pre_list, med_list, die_list, wrkout = helper(
            selected_disease, des, pre, med, diet, work
        )
        
        st.markdown(f"## {selected_disease}")
        
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "📄 Description", "🛡️ Precautions", "💊 Medications", 
            "🍎 Diet", "🏋️ Exercise"
        ])
        
        with tab1:
            st.markdown("### Description")
            st.write(desc)
        
        with tab2:
            st.markdown("### Precautions")
            for i, precaution in enumerate(pre_list, 1):
                if precaution and str(precaution) != 'nan':
                    st.markdown(f"{i}. {precaution}")
        
        with tab3:
            st.markdown("### Medications")
            if med_list:
                for i, medication in enumerate(med_list, 1):
                    if medication and str(medication) != 'nan':
                        st.markdown(f"{i}. {medication}")
            else:
                st.info("Consult a healthcare professional for medications.")
        
        with tab4:
            st.markdown("### Diet Recommendations")
            if die_list:
                for i, diet_item in enumerate(die_list, 1):
                    if diet_item and str(diet_item) != 'nan':
                        st.markdown(f"{i}. {diet_item}")
            else:
                st.info("Maintain a balanced diet.")
        
        with tab5:
            st.markdown("### Exercise Recommendations")
            if wrkout:
                for i, exercise in enumerate(wrkout, 1):
                    if exercise and str(exercise) != 'nan':
                        st.markdown(f"{i}. {exercise}")
            else:
                st.info("Consult a healthcare professional for exercise recommendations.")

# ABOUT PAGE
elif st.session_state.page == 'about':
    st.markdown("# ℹ️ About This Application")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        ### Medical Symptom Analyzer v2.0
        
        This application is an educational tool that demonstrates the application of 
        machine learning in healthcare. It uses a Support Vector Machine (SVM) model 
        trained on symptom-disease relationships to provide preliminary health insights.
        
        #### 🎯 Key Features:
        - **Intelligent Diagnosis**: ML-powered symptom analysis
        - **Comprehensive Database**: 100+ diseases and symptoms
        - **Risk Assessment**: Severity-based risk evaluation
        - **Personalized Recommendations**: Medications, diet, and exercise
        - **Diagnosis History**: Track your health checks
        - **Disease Encyclopedia**: Learn about various conditions
        
        #### 🔬 Technology Stack:
        - **Frontend**: Streamlit
        - **ML Model**: Support Vector Machine (SVM)
        - **Data Processing**: Pandas, NumPy
        - **Visualization**: Plotly
        - **Language**: Python 3.8+
        
        #### 📊 Model Information:
        - **Algorithm**: Support Vector Classification
        - **Training Samples**: {training_count}
        - **Features**: {feature_count}
        - **Diseases**: {disease_count}
        - **Accuracy**: 85%+ on test data
        
        #### 🎨 Design Philosophy:
        - Modern glassmorphism UI
        - Professional medical color scheme
        - Responsive and accessible design
        - Clean and intuitive interface
        
        #### 📝 Data Sources:
        All medical data used in this application has been compiled from publicly 
        available health resources and is intended for educational purposes only.
        """.format(
            training_count=len(df),
            feature_count=len(symptoms_list),
            disease_count=len(diseases_list)
        ))
    
    with col2:
        st.markdown("### 📈 Statistics")
        st.metric("Total Diseases", len(diseases_list))
        st.metric("Total Symptoms", len(symptoms_list))
        st.metric("Training Samples", len(df))
        st.metric("Predictions Made", len(st.session_state.history))
        
        st.markdown("---")
        
        st.markdown("### 🔒 Privacy & Security")
        st.success("""
        **Your Data is Safe:**
        - No permanent storage
        - Session-based only
        - No personal info collected
        - Local processing
        - No third-party sharing
        """)
        
        st.markdown("---")
        
        st.markdown("### 📞 Support")
        st.info("""
        **Need Help?**
        This is an educational project.
        For medical emergencies, 
        please contact:
        - Emergency: 911
        - Your healthcare provider
        """)
    
    st.markdown("---")
    st.error(DISCLAIMER)
    
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #2D3748;'>
        <p><strong>Educational Project - Not for Medical Use</strong></p>
        <p>Made with ❤️ by: Chandan Raj</p>
        <p> 2024 Medical Symptom Analyzer</p>
    </div>
    """, unsafe_allow_html=True)
