import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import zscore


df_raw = pd.read_csv('Primeira Liga 24-25.csv')
n_jogadores = df_raw.shape[0]
n_metricas = df_raw.shape[1]
print (f"Há {n_jogadores} jogadores no dataset")
print (f"Há {n_metricas} métricas no dataset")

# Amostra das primeiras colunas
print(df_raw.dtypes.head(10).to_string())

# Verificar duplicados
duplicados = df_raw.duplicated().sum()
print(f"Há {duplicados} jogadores duplicados")

# Verificar valores ausentes
ausentes = df_raw.isnull().sum()
print(ausentes[ausentes > 0].sort_values(ascending=False).head(5).to_string())

df = df_raw[df_raw['Minutes played'] >= 900].copy()

plt.style.use('seaborn-v0_8-whitegrid')

# GRÁFICO 1:

df['Tot_Ast'] = df['Assists per 90'] + df['Second assists per 90'] + df['Third assists per 90']

df = df.dropna(subset=['Tot_Ast', 'Dribbles per 90'])

df = df[(df['Tot_Ast'] > 0) & (df['Dribbles per 90'] > 0)]

df['z_Ast'] = zscore(df['Tot_Ast'])
df['z_Dri'] = zscore(df['Dribbles per 90'])
df['z_Comb'] = df['z_Ast'] + df['z_Dri']

top10_1 = df.nlargest(10, 'z_Comb')

fig, ax = plt.subplots(figsize=(9, 7))

ax.scatter(df['z_Ast'], df['z_Dri'], c='lightgray', alpha=0.7)
ax.scatter(top10_1['z_Ast'], top10_1['z_Dri'], c='red', s=120, edgecolor='black')

for _, r in top10_1.iterrows():
    ax.text(r['z_Ast'] + 0.1, r['z_Dri'] + 0.05, r['Player'], weight='bold', fontsize=10)

ax.spines[['top', 'right']].set_visible(False)
ax.spines[['left', 'bottom']].set_position('zero')
ax.set_xlabel('z-score: Assistências + 2ª Assitencias + 3ª Assistencias por 90 minutos', loc='right', weight='bold')
ax.set_ylabel('z-score: Dribles tentados por 90 minutos', loc='top', weight='bold')
ax.set_title('Primeira Liga: Criatividade vs Transporte, min 900 minutos', pad=20, weight='bold')

plt.tight_layout()
plt.show()

# GRÁFICO 2:

top5_2 = df.nlargest(5, 'Goals').sort_values('Goals')

y = np.arange(5) * 6 

fig, ax = plt.subplots(figsize=(9, 12))

ax.scatter([0]*5, y, s=(top5_2['xG'] * 4.8)**2, c='orange', alpha=0.9, edgecolor='k')
ax.scatter([2.5]*5, y, s=(top5_2['Goals'] * 4.8)**2, c='dodgerblue', alpha=0.9, edgecolor='k')

for i, (_, r) in enumerate(top5_2.iterrows()):
    ax.text(0, y[i], f"{r['xG']:.2f}", ha='center', va='center', weight='bold')
    ax.text(2.5, y[i], f"{r['Goals']}", ha='center', va='center', weight='bold')

ax.set_yticks(y)
ax.set_yticklabels(top5_2['Player'], weight='bold')
ax.set_xticks([0, 2.5])
ax.set_xticklabels(['xG', 'Golos'], weight='bold', fontsize=12)

ax.set_xlim(-1, 4.2)
ax.set_ylim(-2, max(y) + 4.5) 

ax.set_title('xG (Expected Goals) vs Golos, top 5 Primeira Liga 24-25', weight='bold', pad=20)
ax.spines[['top', 'right', 'left', 'bottom']].set_visible(False)
ax.grid(axis='x', visible=False)

plt.tight_layout()
plt.show()