# ==========================================
# HOUSE PRICE PREDICTION (GUI + ANIMATION)
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from tkinter import *
from tkinter import messagebox
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# ------------------------------------------
# 1. LOAD & TRAIN MODEL
# ------------------------------------------
df = pd.read_csv("housing.csv")
df = df.drop('Address', axis=1)

X = df.drop('Price', axis=1)
y = df['Price']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

# ------------------------------------------
# 2. CREATE GUI WINDOW
# ------------------------------------------
root = Tk()
root.title("🏠 House Price Predictor")
root.geometry("500x500")
root.configure(bg="#1e1e2f")

# ------------------------------------------
# 3. INPUT FIELDS (ANIMATED APPEARANCE)
# ------------------------------------------

labels_text = [
    "Avg Area Income",
    "House Age",
    "Rooms",
    "Bedrooms",
    "Population"
]

entries = []


def create_input(y, text):
    label = Label(root, text=text, fg="white", bg="#1e1e2f", font=("Arial", 11))
    label.place(x=50, y=y)

    entry = Entry(root, width=20, font=("Arial", 11))
    entry.place(x=250, y=y)

    entries.append(entry)


# Animate inputs (appear one by one)
def animate_inputs(index=0):
    if index < len(labels_text):
        create_input(50 + index * 50, labels_text[index])
        root.after(200, animate_inputs, index + 1)


animate_inputs()


# ------------------------------------------
# 4. PREDICT FUNCTION
# ------------------------------------------

def predict_price():
    try:
        values = [float(e.get()) for e in entries]

        input_data = pd.DataFrame([values], columns=X.columns)
        predicted_price = model.predict(input_data)[0]

        messagebox.showinfo("Prediction",
                            f"🏠 Predicted Price: ₹ {round(predicted_price, 2)}")

        show_animation(values, predicted_price)

    except:
        messagebox.showerror("Error", "Please enter valid numbers!")


# ------------------------------------------
# 5. ANIMATED GRAPH
# ------------------------------------------

def show_animation(values, predicted_price):
    plt.style.use("dark_background")

    labels = ['Income', 'House Age', 'Rooms', 'Bedrooms', 'Population', 'Price']
    values = values + [predicted_price]

    fig, ax = plt.subplots(figsize=(10, 5))
    colors = ['cyan', 'blue', 'lime', 'yellow', 'orange', 'red']

    bars = ax.bar(labels, [0] * len(values), color=colors)

    ax.set_title("Prediction", fontsize=14)
    ax.set_ylim(0, max(values) * 1.2)

    # Animate
    for step in range(1, 101):
        for i, bar in enumerate(bars):
            bar.set_height(values[i] * step / 100)
        plt.pause(0.02)

    # Final labels
    for i, v in enumerate(values):
        ax.text(i, v, f"{round(v, 2)}", ha='center', color='white')

    plt.show()


# ------------------------------------------
# 6. BUTTON
# ------------------------------------------

btn = Button(root, text="Predict Price 💰",
             command=predict_price,
             bg="#00c6ff", fg="black",
             font=("Arial", 12, "bold"))

btn.place(x=170, y=350)

# ------------------------------------------
# RUN APP
# ------------------------------------------
root.mainloop()