#Import de la librairie streamlit
import streamlit as st


#Configuration de base de la page
st.set_page_config(
    layout="wide",
    page_title="MovieLens App For Data Analysis",
    page_icon="🎬"
)

#Navigation vers les différentes pages de l'application
st.sidebar.title("Navigation")
page1=st.Page("page1.py",title="Overview", icon="🎬") 
page2=st.Page("page2.py",title="Tags Insights", icon="📊")
page3=st.Page("page3.py",title="Movies Exploration", icon="🎥")

pg=st.navigation ([page1,page2,page3])
pg.run()