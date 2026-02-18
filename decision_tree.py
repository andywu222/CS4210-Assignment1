#-------------------------------------------------------------------------
# AUTHOR: Andy Wu
# FILENAME: decision_tree.py
# SPECIFICATION: Reads contact_lens.csv, encodes categorical variables, trains a depth-2
#                decision tree using entropy, and plots the resulting tree.
# FOR: CS 4210 - Assignment #1
# TIME SPENT: Too Long
#-------------------------------------------------------------------------

#IMPORTANT NOTE: DO NOT USE ANY ADVANCED PYTHON LIBRARY TO COMPLETE THIS CODE SUCH
#AS numpy OR pandas. You have to work here only with standard
# dictionaries, lists, and arrays

#importing some Python libraries
from sklearn import tree
import matplotlib.pyplot as plt
import csv
db = []
X = []
Y = []

# reading the data in a csv file
with open('contact_lens.csv', 'r') as csvfile:
    reader = csv.reader(csvfile)
    for i, row in enumerate(reader):
        if i > 0:  # skipping the header
            # strip whitespace just in case
            row = [cell.strip() for cell in row]
            db.append(row)

#encode the original categorical training features into numbers and add to the 4D
#array X.
#--> add your Python code here
def encode(mapping, value):
    if value not in mapping:
        mapping[value] = len(mapping)
    return mapping[value]

age_map = {}
spec_map = {}
astig_map = {}
tear_map = {}

for row in db:
    x_row = [
        encode(age_map, row[0]),
        encode(spec_map, row[1]),
        encode(astig_map, row[2]),
        encode(tear_map, row[3]),
    ]
    X.append(x_row)
# X =

# encode the original categorical training classes into numbers and add to vector Y.
#--> addd your Python code here
class_map = {}
for row in db:
    Y.append(encode(class_map, row[4]))
# Y =

#fitting the depth-2 decision tree to the data using entropy as your impurity
#measure
#--> addd your Python code here
clf = tree.DecisionTreeClassifier(criterion='entropy', max_depth=2, random_state=0)
clf = clf.fit(X, Y)
#clf =

#plotting decision tree
tree.plot_tree(clf, feature_names=['Age', 'Spectacle', 'Astigmatism', 'Tear'],
class_names=['Yes','No'], filled=True, rounded=True)
plt.show()
