import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_excel(r'C:\Users\labar\Downloads\MTP_stuff\Prabal\Prabal\Test_dm_texture_2025_11_21_22_15_23\Test_Results_dm_texture.xlsx')
df2=pd.read_csv(r'C:\Users\labar\Downloads\MTP_stuff\Prabal\Prabal\Test_dc_texture2_2025_11_21_23_26_22\Test_Results_dc_texture2.csv')
df3=pd.read_csv(r'C:\Users\labar\Downloads\MTP_stuff\Prabal\Prabal\Test_plain_1_2025_11_18_17_47_42\Test_Results_plain_1.csv', on_bad_lines='skip')


plt.figure(figsize=(12,6))
plt.plot(df.iloc[:, 0], df.iloc[:, 4],label="Mixed texture")
plt.plot(df2.iloc[:, 0], df2.iloc[:, 3],label="Circular texture")
plt.plot(df3.iloc[:, 0], df3.iloc[:, 3],label="Non textured")
#plt.xscale("log")
plt.xlabel("Time")
plt.ylabel("μ")
plt.title("μ vs Time")
plt.grid(True)
plt.legend()
#plt.xlim([xmin, xmax])

plt.show()

window_size = 20  # adjust based on smoothing needed
y_data = df.iloc[:, 4]
x_data1 = df.iloc[:, 0]
y_data2 = df2.iloc[:, 3]
x_data2 = df2.iloc[:, 0]
y_data3 = df3.iloc[:, 3]
x_data3 = df3.iloc[:, 0]
y_smooth = y_data.rolling(window=window_size).mean()
y_smooth2 = y_data2.rolling(window=window_size).mean()
y_smooth3 = y_data3.rolling(window=window_size).mean()

plt.figure(figsize=(12, 6))
plt.plot(x_data1, y_data, alpha=0.3)
plt.plot(x_data1, y_smooth, color='blue', linewidth=2, label='Mixed texture')
plt.plot(x_data2, y_data2, alpha=0.3)
plt.plot(x_data2, y_smooth2, color='red', linewidth=2, label='Circular texture')
plt.plot(x_data3, y_data3, alpha=0.3)
plt.plot(x_data3, y_smooth3, color='green', linewidth=2, label='Non textured')
plt.xlabel("Time")
plt.ylabel("μ")
plt.title("μ_avg vs Time ")
plt.legend()
plt.grid(True)
plt.show()

x_data = np.linspace(0, 1200, 1201)
x_data
p=0.105
k=0.0002
t=0.0041
window_size =20
def model(x, p, k, t):
    return p * (np.exp(-k * x) - np.exp(-(k * x) / t)) / (np.exp(-1) - np.exp(-1/t))
y = model(x_data, p, k, t)
plt.plot(x_data, y)

y_data=df.iloc[:, 3]
x_data1=df.iloc[:,0]
y_smooth = y_data.rolling(window=window_size).mean()
plt.plot(x_data1, y_smooth)
plt.xlabel("x")
plt.ylabel("y")
plt.title("Plot of y vs x")
plt.grid(True)
plt.show()

import numpy as np
import matplotlib.pyplot as plt

# Parameters
p = 0.105
k = 0.0002
t = 0.0041
window_size = 20

# Model
def model(x, p, k, t):
    return p * (np.exp(-k * x) - np.exp(-(k * x) / t)) / (np.exp(-1) - np.exp(-1/t))

# Data
x_data = np.linspace(0, 1200, 1201)
y = model(x_data, p, k, t)

y_data = df.iloc[:, 3]
x_data1 = df.iloc[:, 0]
y_smooth = y_data.rolling(window=window_size).mean()

plt.figure(figsize=(12,8))
plt.plot(x_data, y, linewidth=5, label='Model Curve', linestyle='-', alpha=0.9)
plt.plot(x_data1, y_smooth, linewidth=3.5, label=' Experimental data (Mixed texture)', linestyle='--', alpha=0.9,color='red')

plt.xlabel("Time (s)", fontsize=14, fontweight='bold')
plt.ylabel("Averaged-coefficient of Friction(μ)", fontsize=14, fontweight='bold')
#plt.title("Curve Fitting of Model vs Experimental Data", fontsize=16, fontweight='bold')


plt.legend(fontsize=13, frameon=True, shadow=True)
plt.grid(True, linestyle='--', linewidth=0.6, alpha=0.6)


plt.xticks(fontsize=12)
plt.yticks(fontsize=12)

plt.gca().spines['right'].set_visible(False)
plt.gca().spines['top'].set_visible(False)

plt.tight_layout()
plt.show()
