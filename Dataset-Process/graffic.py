import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from cleanData import loadDataSet


def multiLine(dataSetTimeline):
    plt.figure(figsize=(10, 6))
    plt.plot(
        dataSetTimeline["month"], dataSetTimeline["hydropower"], label="hydropower"
    )
    plt.plot(
        dataSetTimeline["month"], dataSetTimeline["solar_energy"], label="solar_energy"
    )
    plt.plot(
        dataSetTimeline["month"], dataSetTimeline["wind_energy"], label="wind_energy"
    )
    plt.title("Tendencia de interés global por fuente de energía")
    plt.xlabel("Fecha")
    plt.ylabel("Nivel de interés")
    plt.legend()
    plt.savefig("results/interesGlobal.jpg")


def geoMap(countries):
    names = [c.lower().replace(" ", "_") for c in countries.columns]
    names = names[1:-1]
    count = 0
    for name in names:
        if count == 0:
            fig = px.choropleth(
                countries,
                locations="country_english",
                locationmode="country names",
                color=name,
                title="Countries on DataSet",
                color_continuous_scale="YlOrRd",
            )
            fig.write_image("results/map_" + name + ".jpg")

        else:
            fig = px.choropleth(
                countries,
                locations="country_english",
                locationmode="country names",
                color=name,
                title="Interés por " + name + " (por país)",
                color_continuous_scale="YlOrRd",
            )

            fig.write_image("results/map_" + name + ".jpg")
        count += 1


def top(countries, name):
    top_solar = countries.sort_values(name, ascending=False).head(10)
    plt.figure(figsize=(8, 6))
    sns.barplot(
        data=top_solar,
        y="country",
        x=name,
        hue="country",
        palette="plasma",
        legend=False,
    )
    plt.title(f"Top 10 países con mayor interés en {name.replace('_', ' ')}")
    plt.xlabel("Nivel de interés")
    plt.ylabel("País")
    plt.tight_layout()
    plt.savefig("results/" + name + ".png")


def generateTop():
    countries = loadDataSet("data/mergedCountriesEnglish.csv")
    geoMap(countries)
    names = [c.lower().replace(" ", "_") for c in countries.columns]
    names = names[1:-1]
    for name in names:
        top(countries, name)


def graffics(dataSetTimeline):
    multiLine(dataSetTimeline)
    generateTop()
