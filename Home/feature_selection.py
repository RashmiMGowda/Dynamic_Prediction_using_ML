import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.feature_selection import RFE
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import LabelEncoder
from pandas.api.types import is_string_dtype

def featureSelectionAlgorithm(fileName,target_column,nooffeatures):
    df = pd.read_csv('Home/media/database_files/' + fileName).dropna(axis=0)
    for f in df.columns.values.tolist():
        if is_string_dtype(df[f]):
            le = LabelEncoder()
            df[f] = le.fit_transform(df[f])
    x = df.drop(target_column, axis=1)  # Feature Matrix
    y = df[target_column]  # Target Variable
    try:
        model = LinearRegression()
        if nooffeatures <= 0:
            no_of_fea_to_remove = int((len(df.columns.values.tolist()) / 4))
            rfe = RFE(model, no_of_fea_to_remove)
        else:
            nooffeatures = (len(df.columns.values.tolist())-1) - nooffeatures
            rfe = RFE(model, nooffeatures)
        X_rfe = rfe.fit_transform(x, y)
        model.fit(X_rfe, y)
        features = [f for i, f in zip(rfe.support_, x.columns.values.tolist()) if i == False]
    except Exception as e:
        print(e)
        featureimportance = LogisticRegression(max_iter=1000)
        if nooffeatures <= 0:
            no_of_fea_to_remove = int((len(df.columns.values.tolist()) / 4))
            rfe = RFE(featureimportance, no_of_fea_to_remove)
        else:
            nooffeatures = (len(df.columns.values.tolist()) - 1) - nooffeatures
            rfe = RFE(featureimportance, nooffeatures)
        rfe = rfe.fit(x, y)
        features = [f for i, f in zip(rfe.support_, x.columns.values.tolist()) if i == False]
    print("important feature are : ",features)
    return features


