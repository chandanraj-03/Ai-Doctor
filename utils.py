import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
from config import RISK_THRESHOLDS, EMERGENCY_SYMPTOMS, CONFIDENCE_THRESHOLDS
import streamlit as st

DISEASE_SPECIALIST_MAP = {
    "Fungal infection": "dermatologist",
    "Allergy": "allergist",
    "GERD": "gastroenterologist",
    "Chronic cholestasis": "hepatologist",
    "Drug Reaction": "pharmacist",
    "Peptic ulcer disease": "gastroenterologist",
    "AIDS": "infectious disease specialist",
    "Jaundice": "hepatologist",
    "Typhoid": "infectious disease specialist",
    "Malaria": "infectious disease specialist",
    "Chicken pox": "pediatrician",
    "Dengue": "infectious disease specialist",
    "Hepatitis A": "hepatologist",
    "Hypertension": "cardiologist",
    "Diabetes": "endocrinologist",
    "Bronchial Asthma": "pulmonologist",
    "Cervical spondylosis": "orthopedic",
    "Gastroenteritis": "gastroenterologist",
    "Migraine": "neurologist",
    "Paralysis (brain hemorrhage)": "neurologist",
    "Stroke": "neurologist",
    # Add more as needed
}

def get_doctor_search_url(disease_name: str) -> str:
    specialist = DISEASE_SPECIALIST_MAP.get(disease_name, "doctor")
    query = f"{specialist} near me"
    return f"https://www.google.com/maps/search/{query.replace(' ', '+')}"

def calculate_symptom_severity(symptoms, severity_df):
    if not symptoms or severity_df is None:
        return 0.0
    total_weight = 0
    count = 0
    for symptom in symptoms:
        if symptom in severity_df['Symptom'].values:
            weight = severity_df.loc[severity_df['Symptom'] == symptom, 'weight'].iloc[0]
            total_weight += weight
            count += 1
    if count == 0:
        return 0.0
    avg_weight = total_weight / count
    return min(avg_weight / 7.0, 1.0)

def get_risk_level(severity_score):
    if severity_score < RISK_THRESHOLDS['low']:
        return 'Low', '#06A77D', '🟢'
    elif severity_score < RISK_THRESHOLDS['medium']:
        return 'Medium', '#F77F00', '🟡'
    else:
        return 'High', '#D62246', '🔴'

def check_emergency_symptoms(symptoms):
    return any(symptom in EMERGENCY_SYMPTOMS for symptom in symptoms)

def get_top_predictions(model, input_vector, diseases_list, top_n=3):
    try:
        decision_scores = model.decision_function([input_vector])[0]
        exp_scores = np.exp(decision_scores - np.max(decision_scores))
        probabilities = exp_scores / exp_scores.sum()
        top_indices = np.argsort(probabilities)[-top_n:][::-1]
        return [(diseases_list[i], probabilities[i]) for i in top_indices]
    except Exception:
        pred = model.predict([input_vector])[0]
        return [(diseases_list[pred], 1.0)]

def get_confidence_level(probability):
    if probability >= CONFIDENCE_THRESHOLDS['high']:
        return 'High Confidence', '#06A77D', '✅'
    elif probability >= CONFIDENCE_THRESHOLDS['medium']:
        return 'Medium Confidence', '#F77F00', '⚠️'
    else:
        return 'Low Confidence', '#D62246', '❓'

def create_severity_chart(symptoms, severity_df):
    if not symptoms:
        return None
    rows = []
    for symptom in symptoms:
        if symptom in severity_df['Symptom'].values:
            weight = severity_df.loc[severity_df['Symptom'] == symptom, 'weight'].iloc[0]
            display = symptom.replace('_', ' ').title()
            rows.append({'Symptom': display, 'Severity': weight})
    if not rows:
        return None
    df = pd.DataFrame(rows)
    fig = go.Figure(data=[
        go.Bar(
            x=df['Symptom'],
            y=df['Severity'],
            marker=dict(color=df['Severity'], colorscale='RdYlGn_r', showscale=True,
                        colorbar=dict(title='Severity')),
            text=df['Severity'],
            textposition='auto'
        )
    ])
    fig.update_layout(
        title=dict(text='Symptom Severity Analysis', font=dict(color='#2D3748')),
        xaxis=dict(title='Symptoms', title_font=dict(color='#2D3748'), tickfont=dict(color='#2D3748')),
        yaxis=dict(title='Severity Score', title_font=dict(color='#2D3748'), tickfont=dict(color='#2D3748')),
        template='plotly_white', height=400, showlegend=False,
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)'
    )
    return fig

def create_confidence_chart(predictions):
    if not predictions:
        return None
    diseases = [p[0] for p in predictions]
    probs = [p[1] * 100 for p in predictions]
    fig = go.Figure(data=[
        go.Pie(labels=diseases, values=probs, hole=0.4,
               marker=dict(colors=['#2E86AB', '#06A77D', '#F77F00']),
               textinfo='label+percent', textposition='auto', textfont=dict(color='white'))
    ])
    fig.update_layout(
        title=dict(text='Prediction Confidence Distribution', font=dict(color='#2D3748')),
        template='plotly_white', height=400, showlegend=True,
        legend=dict(font=dict(color='#2D3748')),
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)'
    )
    return fig

def create_risk_gauge(severity_score):
    risk_level, color, _ = get_risk_level(severity_score)
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=severity_score * 100,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': f"Risk Level: {risk_level}", 'font': {'color': '#2D3748'}},
        number={'font': {'color': '#2D3748'}},
        delta={'reference': 0, 'font': {'color': '#2D3748'}},
        gauge={
            'axis': {'range': [None, 100], 'tickfont': {'color': '#2D3748'}},
            'bar': {'color': color},
            'steps': [
                {'range': [0, 30], 'color': "rgba(144, 238, 144, 0.3)"},
                {'range': [30, 60], 'color': "rgba(255, 255, 224, 0.3)"},
                {'range': [60, 100], 'color': "rgba(240, 128, 128, 0.3)"}
            ],
            'threshold': {'line': {'color': "red", 'width': 4}, 'thickness': 0.75, 'value': 90}
        }
    ))
    fig.update_layout(height=300, margin=dict(l=20, r=20, t=50, b=20),
                      paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                      font={'color': '#2D3748'})
    return fig

def format_recommendations(precautions, medications, diets, workouts):
    return {
        'precautions': [p for p in precautions if p and str(p) != 'nan'],
        'medications': medications if medications else [],
        'diets': diets if diets else [],
        'workouts': workouts if workouts else []
    }

def generate_report_data(symptoms, predictions, severity_score, recommendations):
    risk_level, _, _ = get_risk_level(severity_score)
    return {
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'symptoms': symptoms,
        'severity_score': severity_score,
        'risk_level': risk_level,
        'predictions': predictions,
        'recommendations': recommendations
    }

def add_to_history(report_data):
    if 'history' not in st.session_state:
        st.session_state.history = []
    st.session_state.history.append(report_data)

def get_history():
    if 'history' not in st.session_state:
        st.session_state.history = []
    return st.session_state.history

def export_to_csv(report_data):
    data = {
        'Timestamp': [report_data['timestamp']],
        'Symptoms': [', '.join(report_data['symptoms'])],
        'Risk Level': [report_data['risk_level']],
        'Severity Score': [f"{report_data['severity_score']:.2%}"],
        'Top Prediction': [report_data['predictions'][0][0]],
        'Confidence': [f"{report_data['predictions'][0][1]:.2%}"]
    }
    df = pd.DataFrame(data)
    return df.to_csv(index=False)
