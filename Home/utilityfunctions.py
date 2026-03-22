from .models import DatasetRepository,ResultRepository
import pandas as pd
from pandas.api.types import is_string_dtype, is_int64_dtype, is_float_dtype
import warnings
import sklearn.exceptions
warnings.filterwarnings("ignore", category=sklearn.exceptions.UndefinedMetricWarning)

def dataInsert(uid,fileName, fileType,myFile):
    DR = DatasetRepository()
    DR.userID = uid
    DR.datasetName = fileName
    DR.datasetType = fileType
    DR.dataset = myFile
    DR.save()
    return DR.id

def resultRepository(uid,dataid,selected_features,selected_target,algorithm_name,model_path,accuracy,lable_encoder_dict,fileName):
    RR=ResultRepository(user_id=uid,dataid=dataid,selected_features=selected_features,selected_target=selected_target,algorithm_name=algorithm_name,model_path=model_path,accuracy=accuracy,lable_encoder_dict=lable_encoder_dict,fileName=fileName)
    RR.save()
    return RR.id
def getresultRepository(predictid):
    return ResultRepository.objects.get(pk=predictid)

def getresultRepositoryall(uid):
    return ResultRepository.objects.filter(user_id=uid)

def getXandY(id,selected_feature,selected_target):
    lable_encoder_dict={}
    problemType='regression'
    data_row=DatasetRepository.objects.get(pk=id)
    dataset_url=data_row.dataset
    dataset=pd.read_csv(dataset_url).dropna(axis=0)
    features = dataset.columns.values.tolist()
    Y = dataset[selected_target]
    X = dataset

    #identity problem type
    if is_string_dtype(X[selected_target]):
        problemType = 'classification'
    if is_int64_dtype(X[selected_target]) or is_float_dtype(X[selected_target]):
        redundant_values_count=len(X[selected_target].value_counts())
        total_values_count=len(X[selected_target])
        if redundant_values_count <= int(total_values_count/redundant_values_count) :
            problemType = 'classification'
    for f in features:
        if f not in selected_feature:
            X=X.drop(f, axis=1)
            continue
        if is_string_dtype(X[f]):
            from sklearn.preprocessing import LabelEncoder
            le=LabelEncoder()
            X[f]=le.fit_transform(X[f])

            #prepare dict for display
            keys=le.classes_
            values=le.transform(keys)
            import itertools
            key_value=[]
            for (key,value) in zip(keys, values):
                key_value.append([key,value])
            lable_encoder_dict[f]=key_value
            problemType = 'classification'

    return X,Y,problemType,lable_encoder_dict
def get_data(id, attribute):
    DR = DatasetRepository()
    data=DR.objects.all(userID=id)
    return data.attribute
