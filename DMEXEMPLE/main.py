import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#Configuration de l'affichage
st.set_page_config(
    page_title="Devoir maison - Master MIMO - 2026",
    page_icon=":python:",
    layout="wide",
    initial_sidebar_state="expanded",
)
st.title("Devoir maison - Master MIMO - 2026 - Arthur ALIX")

#chargement du jeu de données
def chargement_donnees() -> pd.DataFrame:
    """Cette fonction permet de charger les données depuis le fichier csv soil_pollution_diseases.csv et de les charger dans un dataframe pandas.
    :return: un dataframe pandas"""
    donnees = pd.read_csv("data/soil_pollution_diseases.csv")
    return donnees

#question 4.1
def visualisation_donnees(dtww :pd.DataFrame) -> None:
    """Cette fonction permet d'afficher le jeu de données issu du fichier csv
    
    :param dtww: le dataframe contenant les données issues du fichier csv
    :return: la fonction retourne le dataframe dtww possédant les données du fichier csv, affecté à la variable df"""
    
    
    #visualisation
    st.write("## Jeu de données :")
    st.dataframe(dtww)

#question 4.2
def indicateurs_statistiques(data_frame :pd.DataFrame) -> None:
    """Cette fonction permet à l'utilisateur de consulter les informations suivantes, le polluant le plus courant du jeu de données, le pays le plus cité et le moins cité ou encore
    la première et la dernière date de mesure présente dans le dataframe
    :param data_frame: le dataframe avec les données
    :return: None"""
    st.write("## Indicateurs statistiques")
    st.metric("Polluant le plus courant dans le jeu de données", data_frame["Pollutant_Type"].max())
    st.metric("Pays le plus cité dans le jeu de données :", data_frame["Country"].max())
    st.metric("Pays le moins cité dans le jeu de données :", data_frame["Country"].min())
    st.metric("Date de la première mesure :", data_frame["Date_Reported"].min())
    st.metric("Date de la dernière mesure :", data_frame["Date_Reported"].max())





#question 4.3
def interactions_utilisateur(data_frame :pd.DataFrame) -> None:
    """Cette fonction permet à l'utilisateur d'interagir avec les données présentes dans le dataframe pour en tirer des statistiques.
    :param data_frame: le dataframe avec les données
    :return: None
    """
    st.write("## Interaction avec l'utilisateur")
    col_select = st.selectbox("Sélectionnez une variable chiffrée pour afficher les informations suivantes : moyenne, minimum, maximum, écart-type, médiane et quartiles", data_frame.columns)

    if ((col_select == "Pollutant_Concentration_mg_kg") or (col_select == "Temperature_C") or (col_select == "Soil_pH") or (col_select == "Humidity_%") or (col_select == "Rainfall_mm") or (col_select == "Soil_Organic_Matter_%")):
        st.write(f"Moyenne de {col_select}: {data_frame[col_select].mean()}")
        st.write(f"Maximum de {col_select}: {data_frame[col_select].max()}")
        st.write(f"Minimum de {col_select}: {data_frame[col_select].min()}")
        st.write(f"Ecart-type de {col_select}: {data_frame[col_select].std()}")
        st.write(f"Médiane de {col_select}: {data_frame[col_select].median()}")
        x = np.quantile(data_frame[col_select], [0.25,0.75])
        st.write(f"1er et 3ème quartiles de {col_select}: {x}")
    else:
        st.write(f"Erreur : La colonne {col_select} ne contient pas de numériques.")




#question 4.4

st.write("## Visualisation de graphiques")


#Histogramme 1

def graph1(data_frame :pd.DataFrame) -> None:
    """Cette fonction permet de visualiser un histogramme répertoriant les industries les plus responsables des cancers en Inde
    :param data_frame: le dataframe avec les données
    :return: None
    """

    df_pb = data_frame[(data_frame["Country"] == "India") & (data_frame["Disease_Type"] == "Cancer")]
    comptage = df_pb["Nearby_Industry"].value_counts()

    categories = comptage.index
    frequences = comptage.values

    fig, ax = plt.subplots(figsize=(5, 5))

    ax.bar(categories, frequences, color="skyblue", edgecolor="black")

    ax.set_title("Les industries les plus responsables des cancers en Inde",fontsize=14,)
    ax.set_xlabel("Industries", fontsize=12)
    ax.set_ylabel("Nombre de personnes atteintes", fontsize=12)

    ax.set_xticklabels(categories, ha="right", rotation=45)

    plt.tight_layout()
    st.pyplot(fig, use_container_width=False)





##HISTOGRAMME 2

def graph2(data_frame : pd.DataFrame) -> None:
    """Cette fonction permet d'afficher un histogramme des symptômes contractés par les adultes brésiliens exposés au chromium
    :param data_frame: le dataframe avec les données
    :return: None
    """
    df_seniors_bresil = data_frame[(data_frame["Country"] == "Brazil") & (data_frame["Age_Group_Affected"] == "Adults") & (data_frame["Pollutant_Type"] == "Chromium")]
    comptage2 = df_seniors_bresil["Health_Symptoms"].value_counts()

    categories2 = comptage2.index
    frequences2 = comptage2.values

    fig, ax = plt.subplots(figsize=(10, 8))

    ax.bar(categories2, frequences2, color="blue", edgecolor="black")

    ax.set_title("Les symptômes contractés par les adultes brésiliens exposés au chromium",fontsize=14,)
    ax.set_xlabel("Symptômes constatés", fontsize=12)
    ax.set_ylabel("Individus concernés", fontsize=12)

    ax.set_xticklabels(categories2, ha="right", rotation=45)

    plt.tight_layout()

    st.pyplot(fig, use_container_width=False)



#Camembert 1
def graph3(data_frame : pd.DataFrame) -> None:
    """Cette fonction permet d'afficher un diagramme circulaire portant sur les maladies contractées par les individus exposés aux pesticides
    :param data_frame: le dataframe avec les données
    :return: None
    """
    polluants = data_frame[data_frame["Pollutant_Type"] == "Pesticides"]
    comptage = polluants["Disease_Type"].value_counts() 
    fig, ax = plt.subplots(figsize=(6, 6))

    ax.pie(
            comptage.values,
            labels=comptage.index,
            autopct="%1.1f%%", 
            startangle=90,
            colors=plt.cm.Pastel1.colors,  
            wedgeprops={
                "edgecolor": "white",
                "linewidth": 2,
            }, 
        )

    ax.axis("equal")

    ax.set_title(
            f"Maladies contractées par les individus exposés aux pesticides",
            fontsize=14,
            pad=20,
        )

    st.pyplot(fig, use_container_width=False)



#Camembert 2
def graph4(data_frame : pd.DataFrame) -> None:
    """Cette fonction permet d'afficher un diagramme circulaire portant sur les méthodes agricoles utilisées à proximité de zones contaminées au cadmium
    :param data_frame: dataframe avec les données
    :return: None
    """
    plomb = data_frame[data_frame["Pollutant_Type"] == "Cadmium"]
    comptage = plomb["Farming_Practice"].value_counts() 
    fig, ax = plt.subplots(figsize=(6, 6))

    ax.pie(
            comptage.values,
            labels=comptage.index,
            autopct="%1.1f%%", 
            startangle=90,
            colors=plt.cm.Pastel1.colors,  
            wedgeprops={
                "edgecolor": "white",
                "linewidth": 2,
            }, 
        )

    ax.axis("equal")

    ax.set_title(
            f"Les méthodes agricole utilisées à proximité de zones contaminées au plomb",
            fontsize=14,
            pad=20,
        )
    st.pyplot(fig, use_container_width=False)

###BOITE A MOUSTACHE

def graph_moustache(data_frame : pd.DataFrame) -> None:
    """Cette fonction permet d'afficher un diagramme à moustache représentant la distribution du pH pour chaque méthode agricole
    """
    fig, ax = plt.subplots(figsize=(5, 3))


    df.boxplot(column="Soil_pH", by="Crop_Type", ax=ax, grid=False)

    ax.set_title("Distribution du pH pour chaque méthode agricole")
    ax.set_xlabel("Méthode")
    ax.set_ylabel("pH du sol")
    plt.suptitle("")
    plt.xticks(rotation=45, ha="right")

    plt.tight_layout()
    st.pyplot(fig, use_container_width=False)




df = chargement_donnees()
visualisation_donnees(df)
indicateurs_statistiques(df)
interactions_utilisateur(df)

col1, col2 = st.columns(2) #disposition des différents graphiques sur la page streamlit
with col1:
    graph1(df)
    graph3(df)
    graph_moustache(df)

with col2:
    graph2(df)
    graph4(df)



####NUAGE DE POINTS
#Tentative échouée car les possibilités de création de nuage de point aboutissent à un amas de points ininterprétable
#soil_ph = df["Soil_pH"]
#soil_organic_matter = df["Soil_Organic_Matter_%"]

#fig, ax = plt.subplots(figsize=(10, 6))


#ax.scatter(soil_ph, soil_organic_matter, color="purple", alpha=0.7, edgecolors="white")


#ax.set_title("Relation entre le pH du sol et le pourcentage de matières organiques", fontsize=14)
#ax.set_xlabel("pH du sol")
#ax.set_ylabel("Pourcentage de matières organiques")

#st.pyplot(fig, use_container_width=False)


