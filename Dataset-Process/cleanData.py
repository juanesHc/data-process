import pandas as pd
from translation import translateDataSet

def loadDataSet(dataSetPath):
    return pd.read_csv(dataSetPath)


def infoDataSet(data):
    print("Vista previa de los primeros 10 registros:\n", data.head(10), "\n")
    print("Información del DataFrame:")
    print(data.info())
    print("\n Dimensiones del DataFrame: ", data.shape)


def nullDetection(data):
    print("Cantidad de nulos :", data.isna().sum())
    return data.dropna()


def duplicatedDetection(data):
    print("Cantidad de duplicados:", data.duplicated().sum())
    return data.drop_duplicates()


def validateMonth(data):
    if "month" not in data.columns:
        print("La columna 'month' no existe en el DataFrame")
        return data
    data["month"] = pd.to_datetime(data["month"], errors="coerce")
    invalid_dates = data["month"].isna().sum()
    if invalid_dates > 0:
        print(f"{invalid_dates} filas tienen un formato de fecha inválido.")
        data = data.dropna(subset=["month"])
    return data


def dropDataWithLowInterest(data, threshold=1):
    value_col = data.columns[1]

    data[value_col] = pd.to_numeric(data[value_col], errors="coerce")

    filtered_data = data[data[value_col] > threshold]

    print(
        f"Se eliminaron {(len(data) - len(filtered_data))} filas con valor <= {threshold}."
    )
    return filtered_data.reset_index(drop=True)


def cleanSearchDataSet(dataSetPath):
    data = loadDataSet(dataSetPath)
    print("Información Inicial:")
    infoDataSet(data)
    data.columns = data.columns.str.strip().str.lower().str.replace(" ", "_")
    data = validateMonth(data)
    data = nullDetection(data)
    data = duplicatedDetection(data)

    data = data.reset_index(drop=True)
    print("Información despues de limpieza")
    infoDataSet(data)
    return data


def cleanCountryDataSet(dataSetPath):
    data = loadDataSet(dataSetPath)
    print("Información inicial:")
    infoDataSet(data)

    data.columns = data.columns.str.strip().str.lower().str.replace(" ", "_")

    data = nullDetection(data)
    data = duplicatedDetection(data)

    data = dropDataWithLowInterest(data)

    data = data.reset_index(drop=True)
    data.columns = data.columns.str.replace(r":.*", "", regex=True)


    print("\nInformación después de limpieza:")
    infoDataSet(data)

    return data


def mergeCountryDataSets(hydro, solar, wind):
    merged = hydro.merge(solar, on="country", how="outer")
    merged = merged.merge(wind, on="country", how="outer")
    merged = merged.fillna(0)

    infoDataSet(merged)
    return merged

def dataClean():
    print("limpieza mainDataSet")
    initialDataSet = cleanSearchDataSet("data/multiTimeline.csv")
    print("limpieza dataset solar energy")
    solarClean = cleanCountryDataSet("data/geoMapSolarEnergy.csv")
    print("limpieza dataset wind energy")
    windClean = cleanCountryDataSet("data/geoMapWindEnergy.csv")
    print("limpieza dataset hydro power")
    hydroClean = cleanCountryDataSet("data/geoMapHydroPower.csv")
    merged_countries = mergeCountryDataSets(hydroClean, solarClean, windClean)
    merged_countries.to_csv("data/mergedCountries.csv", index=False)
    translateDataSet(merged_countries)

    return initialDataSet
