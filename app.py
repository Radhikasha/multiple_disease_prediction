# -*- coding: utf-8 -*-
"""
Created on Tue Feb  7 20:12:12 2023

@author: Admin
"""

import pickle
import streamlit as st
from streamlit_option_menu import option_menu


#Loading the saved models

# Update the paths to use relative paths
diabetes_model = pickle.load(open('diabetes_model.sav','rb'))
heart_disease_model = pickle.load(open('heart_disease_model.sav','rb'))
parkinsons_model = pickle.load(open('parkinsons_model.sav','rb'))


#Sidebar for navigation

with st.sidebar:
    
    selected = option_menu('Multiple Disease Prediction System',
                           ['Diabetes Prediction',
                            'Heart Disease Prediction',
                            'Parkinsons Prediction'],
                           icons = ['activity','heart','person'],
                           default_index = 0)
    
    
#Diabetes Prediction Page
if(selected == 'Diabetes Prediction'):
    
    #Page title
    st.title('Diabetes Prediction using ML')
    
    Pregnancies = st.text_input('Number of Pregnancies')
    Glucose = st.text_input('Glucose Level')
    BloodPressure = st.text_input('Blood Pressure value')
    SkinThickness = st.text_input('Skin Thickness value')
    Insulin = st.text_input('Insulin Level')
    BMI = st.text_input('BMI value')
    DiabetesPedigreeFunction = st.text_input('Diabetes Pedigree Function value')
    Age = st.text_input('Age of the Person')
    
    
    #Code for prediction
    diab_diagnosis = ''
    
    #Creating a button for prediction
    
    if st.button('Diabetes Test Result'):
        diab_prediction = diabetes_model.predict([[Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]])
        
        if (diab_prediction[0]==1):
            diab_diagnosis = 'The person is Diabetic'
            
        else:
            diab_diagnosis = 'The person is Not Diabetic'
            
            
    st.success(diab_diagnosis)
    
    
    
            
#Heart Disease Prediction Page
if(selected == 'Heart Disease Prediction'):
    
    #Page title
    st.title('Heart Disease Prediction using ML')
    
    age = st.number_input('Age of the Person')
    sex = st.number_input('Sex of the Person')
    cp = st.number_input('Chest pain types')
    trestbps = st.number_input('Resting Blood Pressure')
    chol = st.number_input('Serum Cholestoral in mg/dl')
    fbs = st.number_input('Fasting blood sugar > 120 mg/dl')
    restecg = st.number_input('Resting Electrocardiographic results')
    thalach = st.number_input('Maximum Heart Rate achieved')
    exang = st.number_input('Exercise Induced Angina')
    oldpeak = st.number_input('ST depression induced by exercise')
    slope = st.number_input('Slope of the peak exercise ST segment')
    ca = st.number_input('Mjor vessels colored by flourosopy')
    thal = st.number_input('thal: 0 = normal; 1 = fixed defect; 2 = reversable defect')
    
    
    #Code for prediction
    heart_diagnosis = ''
    
    #Creating a button for prediction
    
    if st.button('Heart Test Result'):
        heart_prediction = heart_disease_model.predict([[age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]])
        
        if (heart_prediction[0]==1):
            heart_diagnosis = 'The person is suffering from Heart disease'
            
        else:
            heart_diagnosis = 'The person is Not suffering from Heart disease'
            
            
    st.success(heart_diagnosis)
    
    
    

    
#Parkinsons Prediction Page
if(selected == 'Parkinsons Prediction'):
    
    #Page title
    st.title('Parkinsons Prediction using ML')
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader('Vocal Features')
        fo = st.text_input('Average vocal fundamental frequency (Hz)')
        fhi = st.text_input('Maximum vocal fundamental frequency (Hz)')
        flo = st.text_input('Minimum vocal fundamental frequency (Hz)')
        
        st.subheader('Jitter Measurements')
        Jitter_percent = st.text_input('Jitter percentage')
        Jitter_Abs = st.text_input('Absolute jitter (microseconds)')
        RAP = st.text_input('Relative amplitude perturbation')
        PPQ = st.text_input('Five-point period perturbation quotient')
        DDP = st.text_input('Average absolute difference between jitter cycles')
        
        st.subheader('Shimmer Measurements')
        Shimmer = st.text_input('Shimmer')
        Shimmer_dB = st.text_input('Shimmer in decibels')
        APQ3 = st.text_input('Three-point amplitude perturbation quotient')
        APQ5 = st.text_input('Five-point amplitude perturbation quotient')
        APQ = st.text_input('Amplitude perturbation quotient')
        DDA = st.text_input('Average absolute difference between consecutive differences of amplitudes')
    
    with col2:
        st.subheader('Other Measurements')
        NHR = st.text_input('Noise-to-harmonics ratio')
        HNR = st.text_input('Harmonics-to-noise ratio')
        RPDE = st.text_input('Recurrence period density entropy')
        DFA = st.text_input('Detrended fluctuation analysis')
        spread1 = st.text_input('Nonlinear measure of fundamental frequency variation (spread1)')
        spread2 = st.text_input('Nonlinear measure of fundamental frequency variation (spread2)')
        D2 = st.text_input('Correlation dimension')
        PPE = st.text_input('Pitch period entropy')
        
    #Code for prediction
    parkinsons_diagnosis = ''
    
    #Creating a button for prediction
    if st.button('Parkinsons Test Result'):
        # Convert all inputs to float
        input_data = [
            float(fo), float(fhi), float(flo),
            float(Jitter_percent), float(Jitter_Abs), float(RAP),
            float(PPQ), float(DDP), float(Shimmer),
            float(Shimmer_dB), float(APQ3), float(APQ5),
            float(APQ), float(DDA), float(NHR),
            float(HNR), float(RPDE), float(DFA),
            float(spread1), float(spread2), float(D2), float(PPE)
        ]
        
        # Make prediction
        parkinsons_prediction = parkinsons_model.predict([input_data])
        
        if (parkinsons_prediction[0] == 1):
            parkinsons_diagnosis = 'The person is suffering from Parkinsons disease'
        else:
            parkinsons_diagnosis = 'The person is Not suffering from Parkinsons disease'
            
    st.success(parkinsons_diagnosis)