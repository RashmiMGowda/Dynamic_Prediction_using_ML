import pandas as pd
from django.shortcuts import render,redirect
from . import feature_selection, utilityfunctions
from django.http import HttpResponseRedirect
from django.urls import reverse
from . import algorithms
from django.http import JsonResponse
from .models import UserRegistration

def login(request):
    if request.method=='POST':
        UR=UserRegistration.objects.filter(username=request.POST.get('username'),password=request.POST.get('password'))
        if len(UR) > 0:
            request.session['id']=[v for v in UR][0].id
            return redirect('home/')
        else:return render(request,'Home/login.html',{'message':'invalid Username or password'})
    return render(request,'Home/login.html')

def register(request):
    if request.method=='POST':
        registration_details=UserRegistration(username=request.POST.get('username'),mobile=request.POST.get('mobile'),email=request.POST.get('email'),password=request.POST.get('password'))
        registration_details.save()
        return redirect('/',{'message':'Registration successfull'})
    return render(request,'Home/registration.html')

def homePage(request):
    try:
        uid = request.session['id']
        data=utilityfunctions.getresultRepositoryall(uid)
        userRepository={d.id:d.fileName for d in data}
        if request.method=='POST' and request.FILES['dataset']:
            myFile=request.FILES['dataset']
            fileName=myFile.name
            #filetype
            f=fileName.split(".")
            fileType=f[len(f)-1]

            if fileType=='csv':
                dataid = utilityfunctions.dataInsert(uid, fileName, fileType, myFile)
                dataset = pd.read_csv('Home/media/database_files/' + fileName).dropna(axis=0)
                features = dataset.columns.values.tolist()
                featureColumns = {}
                for i in range(len(features)):
                    key = i
                    value = features[i]
                    featureColumns[key] = value
                return render(request, 'Home/features.html', {'features': featureColumns, 'dataid': dataid, 'fileName':fileName})
            return render(request,'Home/home.html',{'userRepository':userRepository})
    except Exception as e:
        print(e)
        return render(request, 'Home/home.html',{'userRepository':userRepository,'error_message':'unable to process file'})
    return render(request, 'Home/home.html',
                  {'userRepository': userRepository})

def featureselection(request,dataid):
    try:
        selected_target=request.POST['selected_target']
        selected_features=request.POST.getlist('selected_feature')
        fileName=request.POST.get('fileName')

        X,Y,problemType,lable_encoder_dict=utilityfunctions.getXandY(dataid,selected_features,selected_target)

        if problemType == 'classification':
            algorithm_name, model_path, accuracy = algorithms.findBestClassificationAlogorithm(X, Y, dataid)
        if problemType == 'regression':
            algorithm_name, model_path, accuracy = algorithms.findBestRegressionAlogorithm(X, Y, dataid)
        #print(lable_encoder_dict)
        predictid=utilityfunctions.resultRepository(request.session['id'],dataid,selected_features,selected_target,algorithm_name,model_path,accuracy,lable_encoder_dict,fileName)
        return redirect('predict/'+str(predictid))
    except Exception as e:
        data = utilityfunctions.getresultRepositoryall(request.session['id'])
        userRepository = {d.id: d.fileName for d in data}
        return render(request, 'Home/home.html', {'userRepository': userRepository,'error_message':e})

def selectfeatures(request):
    target_column=request.GET.get('target_column')
    fileName=request.GET.get('fileName')
    nooffeatures=request.GET.get('nooffeatures')
    imp_features = list(feature_selection.featureSelectionAlgorithm(fileName, target_column,int(nooffeatures)))
    return JsonResponse(imp_features,safe=False)

def predict(request,predictid):
    try:
        RS = utilityfunctions.getresultRepository(predictid)
        selected_features=eval(RS.selected_features)
        selected_target=RS.selected_target
        algorithm_name=RS.algorithm_name
        model_path=RS.model_path
        accuracy=RS.accuracy
        try:
            lable_encoder_dict=eval(RS.lable_encoder_dict)
        except:
            lable_encoder_dict = RS.lable_encoder_dict

        if request.method=="POST":
            userValues=request.POST.getlist('entered_values')
            print("user entered values=",userValues)
            output = algorithms.predictResult(userValues, model_path)
            if output == 'Unable to Predict': output = [output]
            print("Result=",output[0])
            return render(request,"Home/userinput.html",{"predicted_result":output[0],'selected_features': selected_features,'selected_target':selected_target,
                'algorithm_name': algorithm_name,'model': model_path,'accuracy': accuracy, 'lable_encoder_dict': lable_encoder_dict,'predictid':predictid})
        else:
            return render(request, 'Home/userinput.html',{'selected_features': selected_features,'selected_target':selected_target,
                'algorithm_name': algorithm_name,'model': model_path,'accuracy': accuracy, 'lable_encoder_dict': lable_encoder_dict,'predictid':predictid})
    except:
        return render(request, 'Home/userinput.html',
                      {'error_message':'Unable to Predict','selected_features': selected_features,'selected_target':selected_target,'algorithm_name': algorithm_name,
                       'model': model_path,'accuracy': accuracy, 'lable_encoder_dict': lable_encoder_dict,'predictid':predictid})