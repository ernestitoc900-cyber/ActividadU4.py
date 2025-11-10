import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Lista.csv")
print(df)

plt.bar(df["Nombre"], df["Vida"], color="green", label="Vida")
plt.title("Vida De las cartas")
plt.xlabel("Cartas")
plt.ylabel("Puntos")
plt.legend()
plt.show()