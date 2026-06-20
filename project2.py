#important things :
# dataset built in from python library 
# scale it 
# split the data
# apply KNN classification algo
# tune the k 
# apply classification matrices using cinfusion matrix


from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix, classification_report, f1_score

# 2. LOAD THE DATASET (It is fetched directly here)
iris = load_iris()
X = iris.data 
y = iris.target  

print("Dataset successfully loaded!")
print(print(f"Dataset shape: {X.shape} (150 samples, 4 features)"))

#scaling
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

 #train test split 80(training)-20(testing)
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.20, random_state=42, shuffle=True
)


model = KNeighborsClassifier(n_neighbors=5)  #tuning the k 
model.fit(X_train, y_train)


predictions = model.predict(X_test)

print("\n=== Project Evaluation ===")
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))


macro_f1 = f1_score(y_test, predictions, average='macro')
print(f"\nMacro F1-Score: {macro_f1:.4f}")

print("\nDetailed Classification Report:")
print(classification_report(y_test, predictions, target_names=iris.target_names))



# my output------------------
#  python project2.py
# Dataset successfully loaded!
# Dataset shape: (150, 4) (150 samples, 4 features)
# None

# === Project Evaluation ===

# Confusion Matrix:
# [[10  0  0]
#  [ 0  9  0]
#  [ 0  0 11]]

# Macro F1-Score: 1.0000

# Detailed Classification Report:
#               precision    recall  f1-score   support

#       setosa       1.00      1.00      1.00        10
#   versicolor       1.00      1.00      1.00         9
#    virginica       1.00      1.00      1.00        11

#     accuracy                           1.00        30
#    macro avg       1.00      1.00      1.00        30
# weighted avg       1.00      1.00      1.00        30

# PS D:\python_practice\DecodeLab> 