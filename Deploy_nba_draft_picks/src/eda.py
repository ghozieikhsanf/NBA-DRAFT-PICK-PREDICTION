
import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


st.set_page_config(
    page_title=' NBA season 2014-2025 - EDA ',
    layout='wide',
    initial_sidebar_state='expanded'
)

def run():
    # membuat title
    st.title('NBA Draft Pick Prediction')

    # membuat subheader
    st.subheader('EDA untuk analisis Data NBA')

    # menambahkan gambar
    st.image('https://blog.logomyway.com/wp-content/uploads/2017/01/nba-logo-design.jpg',
            caption='https://blog.logomyway.com/wp-content/uploads/2017/01/nba-logo-design.jpg')
    
    # menambahkan deskripsi
    st.write('NBA Draft predict by Ghozie')
    st.write('# EDA')
    st.write('## Simple Exploratory Data')
    st.write('### NBA season 2014-2025')

    # menggunakan sintaks markdown untuk buat garis lurus
    st.markdown('---')

    # magic sintaks
    '''
    Pada page kali ini, penulis akan melakukan eksplorasi sederhana,
    Dataset yg digunakan adalah data nba 2014-2025.
    Data ini berasal dari web nba.com
    '''

    # Show dataframe
    nba_stats = pd.read_csv('nba_stats_2015-2025.csv')
    nba_stats.drop(columns=['DRAFT_ROUND','TEAM_ID','PLAYER_HEIGHT_INCHES','DRAFT_YEAR.1','DRAFT_ROUND.1','DRAFT_NUMBER.1'],axis=1,inplace=True)
    nba_stats.PLAYER_HEIGHT=(
    nba_stats['PLAYER_HEIGHT']
    .str.replace('-',".")
    .str.strip()
    )
    nba_stats['PLAYER_HEIGHT']=nba_stats['PLAYER_HEIGHT'].astype(float)
    
    nba_stats = nba_stats.rename(columns={
    'TEAM_ABBREVIATION': 'TEAM'
    })
    
    nba_stats.dropna(subset=['DRAFT_NUMBER'], inplace=True)
    nba_stats['DRAFT_NUMBER']=nba_stats['DRAFT_NUMBER'].str.replace('Undrafted','0')
    nba_stats['DRAFT_NUMBER']=nba_stats['DRAFT_NUMBER'].astype(int)
    nba_stats["SEASON_START"] = nba_stats["SEASON"].str[:4].astype(int)
    st.dataframe(nba_stats)
    

    
    age_mean = nba_stats.groupby('TEAM')['AGE'].mean().sort_values(ascending=False)

    st.write("### Plot Top 5 Tim dengan Rata-Rata Umur Tertua")

    fig = plt.figure(figsize=(12, 6))
    sns.barplot(
        x=age_mean.head(5).index,
        y=age_mean.head(5).values
    )
    plt.xlabel("Team")
    plt.ylabel("Average Age")
    plt.title("Top 5 Tim Tertua")
    st.pyplot(fig)
    
    st.write("### Plot Top 5 Tim dengan Rata-Rata Umur Termuda")

    fig2 = plt.figure(figsize=(12, 6))
    sns.barplot(
        x=age_mean.tail(5).index,
        y=age_mean.tail(5).values
    )
    plt.xlabel("Team")
    plt.ylabel("Average Age")
    plt.title("Top 5 Tim Termuda")
    st.pyplot(fig2)

    st.write("## Scatter Plot Relationship PTS, AST, REB dengan Draft Number")

    cek_cor = ['PTS', 'AST', 'REB']
    target_cor = nba_stats['DRAFT_NUMBER']

    for col in cek_cor:
        st.write(f"### Scatter Plot: {col} vs DRAFT_NUMBER")

        fig = plt.figure(figsize=(10,6))
        sns.scatterplot(x=nba_stats[col], y=target_cor)
        plt.xlabel(col)
        plt.ylabel("DRAFT_NUMBER")
        plt.title(f"{col} vs Draft Number")
        st.pyplot(fig)
        
if __name__ == '__main__':
    run()
