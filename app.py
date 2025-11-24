import pandas as pd
import pickle as pk
import streamlit as st



# model =  pk.load(open('E:\New folder (2)\House_price\House_prediction_model.pkl','rb'))
model = pk.load(open(r'E:\New folder (2)\House_price\House_prediction_model.pkl','rb'))

st.header('House Prices Predictor')
# data = pd.read_csv('E:\New folder (2)\House_price\Cleaned_data.xls')
data = pd.read_csv(r'E:\New folder (2)\House_price\Cleaned_data.csv')
# data = pd.read_excel('E:/New folder (2)/House_price/Cleaned_data.xls')

loc = st.selectbox('Choose the location', data['location'].unique())
sqft = st.number_input('Enter Total Sqft')
beds = st.number_input('Enter no of bedrooms')
bath = st.number_input('Enter no of Bathrooms')
balc = st.number_input('Enter no of Balcnies')


input = pd.DataFrame([[sqft,bath,balc,beds]],columns=['total_sqft', 'bath', 'balcony', 'bedroom'])

if st.button('Predict Price'):
    output = model.predict(input)
    out_str = 'Price Of the House is ' + str(output[0]*100000)
    st.success(f"Predicted Price: {out_str}")
