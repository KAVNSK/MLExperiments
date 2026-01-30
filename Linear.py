import numpy as np
import matplotlib.pyplot as plt

#Создание датасета
X = [x for x in range(1, 100+1)]
Y = [1.5*x + 35*(np.random.rand()-0.5) for x in X]

#Настройка первого графика
plt.figure(figsize=(10, 10), dpi= 80, facecolor='w', edgecolor='b')
plt.scatter(X, Y, color='blue')
plt.xlabel("X values", fontsize=22); plt.ylabel("Y values", fontsize=22)

#Минимизация beta в y=beta*x+epsilon и выходящим из него a*beta**2-2b*beta+c
a = sum([x**2 for x in X])
b = sum([X[i]*Y[i] for i in range(len(X))])
beta = b/a #Низшая точка параболы

#Настройка второго графика
plt.figure(figsize=(10, 10), dpi= 80, facecolor='w', edgecolor='b')
plt.scatter(X, Y, color='blue')
plt.plot(X, [beta*x for x in X], color='red')
plt.xlabel("X values", fontsize=22); plt.ylabel("Y values", fontsize=22)

#Loss
loss = 1/len(X)*sum((Y[i]-beta*X[i])**2 for i in range(len(X)))
print(loss)

#Для понимания изменение loss по beta
plt.figure(figsize=(10, 10), dpi= 80, facecolor='w', edgecolor='b')
plt.scatter(X, Y, color = 'red')
beta1 = 1
beta2 = 1.5
plt.plot(X, [beta*x for x in X], color='red')
plt.plot(X, [beta1*x for x in X], color='blue', linestyle='--')
plt.plot(X, [beta2*x for x in X], color='blue', linestyle='--')
plt.xlabel("X values", fontsize=22); plt.ylabel("Y values", fontsize=22)

B = [0.1*j for j in range(1, 2)]
LOSS = [1/len(X)*sum((Y[i]-beta0*X[i])**2 for i in range(len(X))) for beta0 in B]

plt.figure(figsize=(100, 100), dpi= 200, facecolor='w', edgecolor='b')
plt.plot(B, LOSS, color = 'green')
plt.axvline(x = beta, linestyle = '--', color = 'red')
plt.axvline(x = beta2, linestyle = '--', color = 'purple')
plt.axvline(x = beta1, linestyle = '--', color = 'purple')
plt.xlabel("beta", fontsize=22); plt.ylabel("loss", fontsize=22)

#Теперь sklearn
from sklearn import linear_model
regr = linear_model.LinearRegression(fit_intercept= False)
X_train = np.array(X).reshape((-1,1))
Y_train = Y
regr.fit(X_train, Y_train)
print(regr.coef_)
print(beta)
regr.predict([[110], [120], [130]])
#plt.show()