import pandas as pd
import numpy as np
import pickle
from sklearn.neighbors import KNeighborsClassifier,KNeighborsRegressor
import sklearn.ensemble as ske
from sklearn.svm import SVC
from sklearn.svm import SVR
from sklearn.svm import SVR
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn import metrics
from sklearn import model_selection, tree
from sklearn.gaussian_process import GaussianProcessClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.neural_network import MLPClassifier
from sklearn.gaussian_process.kernels import RBF
from sklearn.discriminant_analysis import QuadraticDiscriminantAnalysis
from sklearn.metrics import confusion_matrix, r2_score, accuracy_score
from sklearn.linear_model import LinearRegression
from sklearn.kernel_ridge import KernelRidge
import os
from . import algorithm_decisionTreeClassifier
def findBestClassificationAlogorithm(X,Y,dataid):
    # Train test split
    X_train, X_test, y_train, y_test = model_selection.train_test_split(
        X, Y, test_size=0.2)
    training_data = pd.concat([X_train, y_train], axis=1, sort=False)
    training_data = training_data.values.tolist()
    testing_data = X_test.values.tolist()
    # Compare algorithms
    algorithms = {
        "K-Neighbours3":KNeighborsClassifier(n_neighbors=3),
        "Linear SVM":SVC(kernel="linear", C=0.025),
        "RBF SVM":SVC(gamma=2, C=1),
        "Gaussian Process": GaussianProcessClassifier(1.0 * RBF(1.0)),
        "DecisionTree": tree.DecisionTreeClassifier(max_depth=10),
        "RandomForest": ske.RandomForestClassifier(n_estimators=50),
        "Neural Net": MLPClassifier(alpha=1, max_iter=1000),
        "GradientBoosting": ske.GradientBoostingClassifier(n_estimators=50),
        "AdaBoost": ske.AdaBoostClassifier(n_estimators=100),
        "GNB": GaussianNB(),
        "QDA":QuadraticDiscriminantAnalysis(),
        "Decision Tree Classifier-CD":algorithm_decisionTreeClassifier.decisionTreeClassifierCD(training_data,testing_data),
    }

    results = {}
    models = {}
    print("\nTesting Classification algorithms...")
    for algo in algorithms:
        try:
            if algo=='Decision Tree Classifier-CD':
                # decision Tree with categorical data
                my_tree, y_pred = algorithms[algo]
                clf=my_tree
            else:
                clf = algorithms[algo]
                clf.fit(X_train, y_train)
                y_pred=clf.predict(X_test)
            score = accuracy_score(y_test, y_pred)
            print("%s : %f %%" % (algo, score * 100))
            results[algo] = score
            models[algo] = clf
        except:
            pass
    winner = max(results, key=results.get)
    model_path = 'Home/trained_models/' + str(dataid) + ".pkl"
    with open(model_path, 'wb') as f:
        pickle.dump(models[winner], f)
    f.close()
    return winner, model_path, "Accuracy :" + str((results[winner] * 100))

def findBestRegressionAlogorithm(X,Y,dataid):
    # Train test split
    X_train, X_test, y_train, y_test = model_selection.train_test_split(
        X, Y, test_size=0.2)

    # Compare algorithms
    algorithms = {
        "K-Neighbours": KNeighborsRegressor(n_neighbors=5),
        "Linear Regression":LinearRegression(),
        "Linear SVM":  SVR(kernel='linear', C=100, gamma='auto'),
        "GradientBoosting": ske.GradientBoostingRegressor(n_estimators=50),
        "RBF SVM":SVR(kernel='rbf', C=100, gamma=0.1, epsilon=.1),
        "poly SVM":SVR(kernel='poly', C=100, gamma='auto', epsilon=.1, coef0=1),
        "Linear kernel ridge":KernelRidge(kernel='linear', alpha=1.0),
        "Decision Tree Regressor-2":DecisionTreeRegressor(max_depth=2),
        "Decision Tree Regressor-5":DecisionTreeRegressor(max_depth=5),
        "RandomForest": RandomForestRegressor(max_depth=2, random_state=0, n_estimators = 100),
    }

    results = {}
    models={}
    print("\nTesting Regression algorithms...")
    for algo in algorithms:
        try:
            clf = algorithms[algo]
            clf.fit(X_train, y_train)
            y_pred=clf.predict(X_test)
            score = np.sqrt(metrics.mean_squared_error(y_test, y_pred))
            print("%s : %f " % (algo, score * 100))
            results[algo] = score
            models[algo]=clf
        except:
            pass
    winner = min(results, key=results.get)
    model_path = 'Home/trained_models/' + str(dataid) + ".pkl"
    with open(model_path, 'wb') as f:
        pickle.dump(models[winner], f)
    f.close()
    return winner, model_path, "Mean squared error :" + str((results[winner] * 100))

def predictResult(userValues, model_path):
    model = pickle.load(open(model_path, 'rb'))
    try:
        predicted_result=model.predict([userValues])
        return predicted_result
    except:
        try:
            data= algorithm_decisionTreeClassifier.classify(userValues,model)
            return list(data.keys())
        except:
            return "Unable to Predict"
    """if os.path.exists(model_path):
        os.remove(model_path)"""

