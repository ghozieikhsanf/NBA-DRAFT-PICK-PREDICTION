import streamlit as st
import eda
import predict

navigation = st.sidebar.selectbox('Pilih Halaman:',('EDA','Predict a player'))

if navigation == 'EDA':
    eda.run()
elif navigation == 'Predict a player':
    predict.run()