import streamlit as st
import pandas as pd 
import plotly.express as px
from streamlit_option_menu import option_menu
from numerize.numerize import numerize
from streamlit_extras.metric_cards import style_metric_cards


st.set_page_config(page_title="Dashboard", page_icon="🌍", layout="wide")
# st.subheader()
# Exemple de création d'un menu latéral
# with st.sidebar:
#    selected = option_menu(
 #       menu_title="Menu Principal", 
  #      options=["Accueil", "Projets", "Contact"], 
   #     icons=["house", "book", "envelope"], 
    #    menu_icon="cast", 
     #   default_index=0,
    #)

#if selected == "Accueil":
 #   st.title(f"Bienvenue sur l' {selected}")


#Fetch data
#df = pd.read_csv("Data/Salaries.csv")
df=pd.read_csv("Data/customers.csv")
#df
#df = pd.read_excel("Data/ACTE_CHIRURGICAUX.xlsx")
#df

#side bar
st.sidebar.image("images/DataCenter2.4.png",caption="Analytics Dashbord")
st.set_page_config(page_title="Business Analytics Dashboard", page_icon="🌎", layout="wide")  
st.subheader("📈 Business Analytics Dashboard ")


#Filtrer et traitement de filtrage
#st.sidebar.header("Filtrer vos données içi")
#job_title = st.sidebar.multiselect(
 #   "Selectionne Job",
  #   options:=df["job_title"].unique(),
   #  default:=df["job_title"].unique(),
    # placeholder="Choisir un ou plusieurs job title"
#)
#employment_type = st.sidebar.multiselect(
 #   "Selectionne Employment",
  #   options:=df["employment_type"].unique(),
   #  default:=df["employment_type"].unique(),
    # placeholder="Choisir un ou plusieurs employment type"
#)
#experience_level = st.sidebar.multiselect(
 #   "Selectionne Experience",
  #   options:=df["experience_level"].unique(),
   #  default:=df["experience_level"].unique(),
    # placeholder="Choisir un ou plusieurs experience level"
#)

#df_selection = df.query(
 #   "job_title==@job_title & employment_type==@employment_type & experience_level==@experience_level"
#)

st.sidebar.header("Please filter")
department=st.sidebar.multiselect(
    "Filter Department",
     options=df["Department"].unique(),
     default=df["Department"].unique(),
)
country=st.sidebar.multiselect(
    "Filter Country",
     options=df["Country"].unique(),
     default=df["Country"].unique(),
)
businessunit=st.sidebar.multiselect(
    "Filter Business",
     options=df["BusinessUnit"].unique(),
     default=df["BusinessUnit"].unique(),
)

df_selection=df.query(
    "Department==@department & Country==@country & BusinessUnit ==@businessunit"
)

#option menu
from streamlit_option_menu import option_menu
with st.sidebar:
        selected=option_menu(
        menu_title="Main Menu",
         #menu_title=None,
        options=["Home","Stats"],
        icons=["house","book"],
        menu_icon="cast", #option
        default_index=0, #option
        orientation="vertical",
        ) 

def Home():
    with st.expander("Tabular"):
        showData=st.multiselect('Filter: ', df_selection.columns, default=[])
        st.write(df_selection[showData])
    #Compute top analytics

    total1, total2, total3=st.columns(3)

    total1.metric(label="Total Customers", value=df_selection.Gender.count(), delta="All customers")

    total2.metric(label="Total Annual Salary", value= f"{df_selection.AnnualSalary.sum():,.0f}",delta=df.AnnualSalary.median())

    total3.metric(label="Annual Salary", value= f"{ df_selection.AnnualSalary.max()-df.AnnualSalary.min():,.0f}",delta="Annual Salary Range")

    style_metric_cards(background_color="#fffff",border_left_color="#f20045",box_shadow="3px")

    st.markdown("""---""")

Home()
#st.dataframe(df_selection)

#Insertion des graphes
#create divs
div1, div2=st.columns(2)

#pie chart
def pie():
 with div1:
  theme_plotly = None # None or streamlit
  fig = px.pie(df_selection, values='AnnualSalary', names='Department', title='Customers by Country')
  fig.update_layout(legend_title="Country", legend_y=0.9)
  fig.update_traces(textinfo='percent+label', textposition='inside')
  st.plotly_chart(fig, use_container_width=True, theme=theme_plotly)

#bar chart
def barchart():
  theme_plotly = None # None or streamlit
  with div2:
    fig = px.bar(df_selection, y='AnnualSalary', x='Department', text_auto='.2s',title="Controlled text sizes, positions and angles")
    fig.update_traces(textfont_size=18, textangle=0, textposition="outside", cliponaxis=False)
    st.plotly_chart(fig, use_container_width=True, theme="streamlit")

#mysql table
def Stats():
  with st.expander("Tabular"):
  #st.dataframe(df_selection,use_container_width=True)
   shwdata = st.multiselect('Filter :', df.columns, default=["EEID","FullName","JobTitle","Department","BusinessUnit","Gender","Ethnicity","Age","HireDate","AnnualSalary","Bonus","Country","City","id"])
   st.dataframe(df_selection[shwdata],use_container_width=True)

def metrics():
  with st.expander("Tabular"):
  #st.dataframe(df_selection,use_container_width=True)
   shwdata = st.multiselect('Filter :', df.columns, default=["EEID","FullName","JobTitle","Department","BusinessUnit","Gender","Ethnicity","Age","HireDate","AnnualSalary","Bonus","Country","City","id"])
   st.dataframe(df_selection[shwdata],use_container_width=True)
   
def progressbar():
    # Custom CSS pour la couleur de la progress bar
    st.markdown(
        """
        <style>
        .stProgress > div > div > div > div {
            background-image: linear-gradient(to right, #99ff99, #FFFF00);
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    target = 3_000_000_000
    current = df_selection.Gender.count()
    percent = round((current / target) * 100)

    st.subheader("🎯 Progression vers l'objectif")
    mybar = st.progress(0)

    if percent >= 100:
        mybar.progress(100)
        st.success("Target done! 🎉")
    else:
        st.write(
            f"You have **{percent}%** of **{target:,} TZS**"
        )

        for p in range(percent):
            time.sleep(0.05)
            mybar.progress(p + 1)
    
progressbar()

if selected=="Home":
    pie()
    barchart()
   # metrics()

if selected=="Stats":
   metrics()
   #table()
   st.dataframe(df_selection.describe().T,use_container_width=True)
 

 
 






