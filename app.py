import pandas as pd
import pickle as pk
import streamlit as st


model = pk.load('C:\Users\Admin\OneDrive - ADM Techno Private Limited\Projects\new project\Sales_model.pkl','rb')

st.header("Inventory Prediction")
data = pd.read_csv('C:\Users\Admin\OneDrive - ADM Techno Private Limited\Projects\new project\combined2.csv')

Month = st.droupdown("Month", [1,2,3,4,5,6,7,8,9,10,11,12])
Holiday_Promotion = st.droupdown("Holiday/Promotion", [0,1])
Inventory_Level_Cleaned = st.number_input("Inventory Available", min_value=0)
Category = st.droupdown("Category", ['Clothing','Electronics','Furniture','Groceries','Toys'])
Region = st.droupdown("Region", ['East','North','South','West'])
Weather_Condition = st.droupdown("Weather Condition", ['Cloudy','Rainy','Snowy','Sunny'])
Seasonality = st.droupdown("Seasonality", ['Autumn','Spring','Summer','Winter'])
Year = st.droupdown("Year", [2023,2024,2025])   
Day = st.droupdown("Day", [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31])
if st.button("Predict"):
    output = model.predict(input)
    st.title(f"The predicted sales is {output}")
    


  
  

input = pd.DataFrame([[	1,1,1500.0,0.0,0.0,1.0,0.0,0.0,0.0,1.0,0.0,0.0,0.0,1.0,0.0,0.0,1.0,0.0,0.0,0.0,2025,1]],columns=['Month','Holiday/Promotion','Inventory Level Cleaned','Category_Clothing','Category_Electronics','Category_Furniture','Category_Groceries','Category_Toys','Region_East','Region_North','Region_South','Region_West','Weather Condition_Cloudy','Weather Condition_Rainy','Weather Condition_Snowy','Weather Condition_Sunny','Seasonality_Autumn','Seasonality_Spring','Seasonality_Summer','Seasonality_Winter','Year','Day'])