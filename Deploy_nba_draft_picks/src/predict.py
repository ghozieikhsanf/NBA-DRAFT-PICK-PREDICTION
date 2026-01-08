
import streamlit as st
import pandas as pd
import numpy as np
import pickle
import json

# load all models dump
with open('xgb_model.pkl', 'rb') as file_1:
  model_xgb = pickle.load(file_1)


def run():
  
  st.title("Welcome to NBA Draft Pick Prediction!!")
  st.subheader("Player Input Form")
  with st.form("prediction_form"):
    PLAYER_ID = st.text_input("PLAYER_ID", value="" if None else "")
    PLAYER_NAME = st.text_input("PLAYER_NAME", value="Kobe Bryant")

    AGE = st.number_input("AGE", min_value=15, max_value=45, value=23, step=1)

    PLAYER_HEIGHT = st.number_input("PLAYER_HEIGHT (Feet)", 
                                min_value=5.0, max_value=8.0, value=6.7)

    PLAYER_WEIGHT = st.number_input("PLAYER_WEIGHT (lbs)", 
                                min_value=120, max_value=300, value=210)

    COLLEGE = st.text_input("COLLEGE", value="" if None else "")

    COUNTRY = st.text_input("COUNTRY", value="USA")

    DRAFT_YEAR = st.number_input("DRAFT_YEAR", min_value=1947, max_value=2024, value=1996)

    GP = st.number_input("GP (Games Played)", min_value=0, max_value=100, value=80)

    PTS = st.number_input("PTS (Points per Game)", min_value=0.0, max_value=50.0, value=25.2)

    REB = st.number_input("REB (Rebounds per Game)", min_value=0.0, max_value=30.0, value=5.5)

    AST = st.number_input("AST (Assists per Game)", min_value=0.0, max_value=20.0, value=5.5)

    NET_RATING = st.number_input("NET_RATING", min_value=-20.0, max_value=30.0, value=7.4)

    OREB_PCT = st.number_input("OREB_PCT", min_value=0.0, max_value=20.0, value=3.6)

    DREB_PCT = st.number_input("DREB_PCT", min_value=0.0, max_value=40.0, value=10.3)

    USG_PCT = st.number_input("USG_PCT", min_value=0.0, max_value=50.0, value=29.9)

    TS_PCT = st.number_input("TS_PCT (True Shooting %)", min_value=0.0, max_value=100.0, value=54.5)

    AST_PCT = st.number_input("AST_PCT", min_value=0.0, max_value=50.0, value=25.4)

    SEASON = st.text_input("SEASON", value="2001-02")

    SEASON_START = st.number_input("SEASON_START", min_value=1950, max_value=2030, value=2001)

    submit = st.form_submit_button('Predict')

  data_inf = {
    'PLAYER_ID':PLAYER_ID,
    'PLAYER_NAME':PLAYER_NAME,
    'AGE':  AGE,
    'PLAYER_HEIGHT':PLAYER_HEIGHT,
    'PLAYER_WEIGHT':PLAYER_WEIGHT,
    'COLLEGE':COLLEGE,
    'COUNTRY':COUNTRY,
    'DRAFT_YEAR':DRAFT_YEAR,
    'GP':GP,
    'PTS':PTS,
    'REB':REB,
    'AST':AST,
    'NET_RATING':NET_RATING,
    'OREB_PCT':OREB_PCT,
    'DREB_PCT':DREB_PCT,
    'USG_PCT':USG_PCT,
    'TS_PCT':TS_PCT,
    'AST_PCT':AST_PCT,
    'SEASON':SEASON,
    'SEASON_START':SEASON_START,
    }
  data_inf = pd.DataFrame([data_inf])
  st.dataframe(data_inf)

  if submit:      
    # Predict using Linear Regression
    y_pred_inf = model_xgb.predict(data_inf)

    st.write(f'Draft pick pemain {PLAYER_NAME}:', int(y_pred_inf))

if __name__ == '__main__':
    run()
