#程序文件Pex19_1_2.py
from sklearn import datasets, svm
x, y = datasets.load_iris(return_X_y=True)
clf=svm.LinearSVC(C=1,max_iter=10000)
clf.fit(x, y)
yh = clf.predict(x)
print(yh)
print("预测的准确率：",clf.score(x,y))
