import streamlit as st
import pandas as pd
import pickle

pipe=pickle.load(open('pipe.pkl','rb'))

teams=['Sunrisers Hyderabad',
 'Mumbai Indians',
 'Royal Challengers Bangalore',
 'Kolkata Knight Riders',
 'Kings XI Punjab',
 'Chennai Super Kings',
 'Rajasthan Royals',
 'Delhi Capitals']

cities=['Chandigarh', 'Bangalore', 'Cape Town', 'Cuttack', 'Dubai',
       'Hyderabad', 'Abu Dhabi', 'Kolkata', 'Chennai', 'Ranchi', 'Raipur',
       'Centurion', 'Mumbai', 'Jaipur', 'Delhi', 'East London', 'Durban',
       'Port Elizabeth', 'Bengaluru', 'Visakhapatnam', 'Ahmedabad',
       'Pune', 'Nagpur', 'Navi Mumbai', 'Dharamsala', 'Indore',
       'Johannesburg', 'Sharjah', 'Guwahati', 'Kimberley', 'Bloemfontein']

st.title("IPL Win Predictor")
col1,col2=st.columns(2)
with col1:
    Batting_team=st.selectbox('Select the batting team',sorted(teams))
with col2:
    Bowling_team=st.selectbox('Select the bowling team',sorted(teams))

selected_city= st.selectbox('Select the host city',sorted(cities))
target=st.number_input('Target')
col3,col4,col5=st.columns(3)
with col3:
    score=st.number_input('Score')
with col4:
    overs_completed=st.number_input('Overs completed')
with col5:
    wickets_out=st.number_input('Wickets_out')

if st.button('Predict'):
    runs_left=target-score
    balls_left=120 - (overs_completed*6)
    wickets_left=10-wickets_out
    crr=score/overs_completed
    rrr=(runs_left*6) /balls_left
    input_df = pd.DataFrame({'batting_team':[Batting_team],'bowling_team':[Bowling_team],'city':[selected_city],'runs_left':[runs_left],'balls_left':[balls_left],'wickets_left':[wickets_left],'total_runs_x':[target],'crr':[crr],'rrr':[rrr]})
    result=pipe.predict_proba(input_df)
    loss=result[0][0]
    win=result[0][1]
    st.header(Batting_team+ "-" +  str(round(win*100,2))+ "%")
    st.header(Bowling_team+ "-" +  str(round(loss*100,2))+ "%")