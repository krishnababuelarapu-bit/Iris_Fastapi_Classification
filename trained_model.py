from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.datasets import load_iris

from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

from sklearn.metrics import accuracy_score

import joblib



iris = load_iris()

X=iris.data
y=iris.target


X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=23)

model = Pipeline([('scalar',StandardScaler()),('classifier',LogisticRegression())])

model.fit(X_train,y_train)

y_pred =model.predict(X_test)


print('accuracy',accuracy_score(y_test,y_pred))

model_bundel = {
    'model':model,
    'target_names':iris.target_names
}

joblib.dump(model_bundel,'iris_model.joblib')

print('successful')