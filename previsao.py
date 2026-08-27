import pandas as  pd
from sklearn.linear_model import LinearRegression 
import matplotlib.pyplot as plt

df = pd.read_csv('vendas_ficticias.csv')

df ['Data'] = pd.to_datetime(df['Data'])

df_mensal =df.groupby(df['Data']. dt.to_period('M')) ['Valor_Venda'].sum().reset_index()

df_mensal['Mes_Numero'] =df_mensal.index +1

print(df_mensal.head(12))


modelo =LinearRegression()

X =df_mensal [['Mes_Numero']]
Y =df_mensal['Valor_Venda']

modelo.fit(X,Y)
previsao =modelo.predict([[25]])

print(previsao)

plt.scatter(X,Y)
plt.plot(X,modelo.predict(X))
plt.show()
