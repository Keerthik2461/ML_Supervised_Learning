import pandas as pd
import numpy as np
import tkinter as tk
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LinearRegression

data = pd.read_csv("mobile_usage.csv")

le1 = LabelEncoder()
data["Device Model"] = le1.fit_transform(data["Device Model"])

le2 = LabelEncoder()
data["Operating System"] = le2.fit_transform(data["Operating System"])

le3 = LabelEncoder()
data["Gender"] = le3.fit_transform(data["Gender"])

data = data.drop(["User ID"], axis=1)

X = data.drop(["Battery Drain (mAh/day)"], axis=1)
y = data["Battery Drain (mAh/day)"]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

model = LinearRegression()
model.fit(X_scaled, y)

def predict():
    try:
        values = [
            float(device.get()),
            float(os.get()),
            float(app.get()),
            float(screen.get()),
            float(apps.get()),
            float(data_use.get()),
            float(age.get()),
            float(gender.get()),
            float(behavior.get())
        ]

        values = scaler.transform([values])
        result = model.predict(values)

        output.config(text=f"Predicted Battery Drain: {result[0]:.2f} mAh/day")

    except:
        output.config(text="Enter valid numeric values")

root = tk.Tk()
root.title("Battery Drain Prediction - Linear Regression")
root.geometry("520x620")
root.configure(bg="#f4f6f7")

title = tk.Label(root,text="Smartphone Battery Prediction",font=("Arial",18,"bold"),bg="#f4f6f7")
title.pack(pady=10)

font_style=("Arial",12)

tk.Label(root,text="Device Model (0=Pixel5,1=OnePlus9,2=Mi11,3=iPhone12,4=S21)",font=font_style,bg="#f4f6f7").pack()
device=tk.Entry(root,font=font_style,width=25)
device.pack()

tk.Label(root,text="Operating System (0=Android, 1=iOS)",font=font_style,bg="#f4f6f7").pack()
os=tk.Entry(root,font=font_style,width=25)
os.pack()

tk.Label(root,text="App Usage Time (minutes/day)",font=font_style,bg="#f4f6f7").pack()
app=tk.Entry(root,font=font_style,width=25)
app.pack()

tk.Label(root,text="Screen On Time (hours/day)",font=font_style,bg="#f4f6f7").pack()
screen=tk.Entry(root,font=font_style,width=25)
screen.pack()

tk.Label(root,text="Number of Apps Installed",font=font_style,bg="#f4f6f7").pack()
apps=tk.Entry(root,font=font_style,width=25)
apps.pack()

tk.Label(root,text="Data Usage (MB/day)",font=font_style,bg="#f4f6f7").pack()
data_use=tk.Entry(root,font=font_style,width=25)
data_use.pack()

tk.Label(root,text="Age",font=font_style,bg="#f4f6f7").pack()
age=tk.Entry(root,font=font_style,width=25)
age.pack()

tk.Label(root,text="Gender (0=Female, 1=Male)",font=font_style,bg="#f4f6f7").pack()
gender=tk.Entry(root,font=font_style,width=25)
gender.pack()

tk.Label(root,text="User Behavior Class (1-5)",font=font_style,bg="#f4f6f7").pack()
behavior=tk.Entry(root,font=font_style,width=25)
behavior.pack()

tk.Button(root,text="Predict Battery Drain",font=("Arial",13,"bold"),bg="#27ae60",fg="white",command=predict).pack(pady=15)

output=tk.Label(root,text="",font=("Arial",14,"bold"),bg="#f4f6f7")
output.pack(pady=10)

root.mainloop()