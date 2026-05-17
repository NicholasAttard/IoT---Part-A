import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("moisture_data.csv")

plt.plot(data["Moisture"])

# Convert timestamp column to datetime
data["Timestamp"] = pd.to_datetime(data["Timestamp"])
data.set_index("Timestamp", inplace=True)

daily_avg = data.resample("D").mean()
weekly_avg = data.resample("W").mean()

print("Daily averages:")
print(daily_avg)
print("\nWeekly averages:")
print(weekly_avg)

plt.title("Moisture Over Time") 
plt.xlabel("Sample")
plt.ylabel("Moisture")

plt.show()