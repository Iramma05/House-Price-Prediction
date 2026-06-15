import xgboost as xgb
import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler

loaded_model = xgb.Booster()
loaded_model.load_model("model.json")

MIN_AREA = 70
MAX_AREA = 16_000

MIN_BEDROOMS = 1
MAX_BEDROOMS = 12

MIN_BATHROOMS = 1
MAX_BATHROOMS = 11

MIN_PRICE = 1
MAX_PRICE = 2_27_00_000


def normalize_area(area: float):
    scaler = MinMaxScaler(feature_range=(0, 1))
    ds_range = np.array([MIN_AREA, MAX_AREA]).reshape((-1, 1))
    scaler.fit(ds_range)

    normal_value = scaler.transform(np.array([area]).reshape(-1, 1))[0][0]

    return normal_value


def normalize_bedrooms(bedrooms: int):
    scaler = MinMaxScaler(feature_range=(0, 1))
    ds_range = np.array([MIN_BEDROOMS, MAX_BEDROOMS]).reshape((-1, 1))
    scaler.fit(ds_range)

    normal_value = scaler.transform(np.array([bedrooms]).reshape(-1, 1))[0][0]

    return normal_value


def normalize_bathrooms(bathrooms: int):
    scaler = MinMaxScaler(feature_range=(0, 1))
    ds_range = np.array([MIN_BATHROOMS, MAX_BATHROOMS]).reshape((-1, 1))
    scaler.fit(ds_range)

    normal_value = scaler.transform(np.array([bathrooms]).reshape(-1, 1))[0][0]

    return normal_value


def denormalize_price(price: float):
    scaler = MinMaxScaler(feature_range=(0, 1))
    ds_range = np.array([MIN_PRICE, MAX_PRICE]).reshape((-1, 1))
    scaler.fit(ds_range)

    denormal_value = scaler.inverse_transform(np.array([[price]]))[0][0]
    return denormal_value


def predict_price(
    location: str,
    total_area: float,
    balcony: bool,
    parking: bool,
    swimming_pool: bool,
    garden: bool,
    air_conditioning: bool,
    furnished: bool,
    bedrooms: int,
    bathrooms: int,
):
    data_dict = {
        "Total_Area": [normalize_area(total_area)],
        "Balcony": [1 if balcony else 0],
        "Parking": [1 if parking else 0],
        "Swimming_Pool": [1 if swimming_pool else 0],
        "Garden": [1 if garden else 0],
        "Air_Conditioning": [1 if air_conditioning else 0],
        "Furnished": [1 if furnished else 0],
        "bedrooms": [normalize_bedrooms(bedrooms)],
        "bathrooms": [normalize_bathrooms(bathrooms)],
        "City_Agra": [1 if location == "Agra" else 0],
        "City_Bangalore": [1 if location == "Bangalore" else 0],
        "City_Chennai": [1 if location == "Chennai" else 0],
        "City_Delhi": [1 if location == "Delhi" else 0],
        "City_Howrah": [1 if location == "Howrah" else 0],
        "City_Hyderabad": [1 if location == "Hyderabad" else 0],
        "City_Jaipur": [1 if location == "Jaipur" else 0],
        "City_Kolkata": [1 if location == "Kolkata" else 0],
        "City_Lucknow": [1 if location == "Lucknow" else 0],
        "City_Mumbai": [1 if location == "Mumbai" else 0],
        "City_Pune": [1 if location == "Pune" else 0],
    }

    data_df = pd.DataFrame(data_dict)

    prediction = loaded_model.predict(xgb.DMatrix(data=data_df))
    return denormalize_price(prediction[0])
