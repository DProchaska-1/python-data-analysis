# David Prochaska
# DSE 502 Assignment 8 Part 2
# This program creates graphs using NumPy, Pandas, and Matplotlib.

# -------------------------------------
# Problem 1 - Line Graph
# Create sample x and y values
# -------------------------------------

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

x = [1, 2, 3]
y = [2, 4, 1]

plt.plot(x, y)

plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.title("Sample Graph")

plt.show()

# --------------------------------------
# Problem 2 - Scatter Plot
# Generate random data
# --------------------------------------

x = np.linspace(1, 100, 100)	# Creates x-axis values 1 through 100

y = np.random.randint(10, 501, 100)	# Generates 100 random integers

print(y)

plt.scatter(x, y)

plt.xlabel("Position")
plt.ylabel("Random Integer")
plt.title("100 Random Integers Scatter Plot")

plt.show()

# --------------------------------------
# Problem 3 - CSV Financial Graph
# Read financial CSV data
# --------------------------------------

data = pd.read_csv("data/f_data.csv")

plt.plot(data["Month"], data["Open"], label="Open")
plt.plot(data["Month"], data["High"], label="High")
plt.plot(data["Month"], data["Low"], label="Low")
plt.plot(data["Month"], data["Close"], label="Close")

plt.xlabel("Month")
plt.ylabel("Price")
plt.title("ABC Inc Financial Data")

plt.legend()

plt.show()

# --------------------------------------
# Problem 4 - Bar Graph and Pie Chart
# Store population values
# --------------------------------------

countries = ["China", "India", "United States", "Indonesia", "Brazil",
	     "Pakistan", "Nigeria", "Bangladesh", "Russia", "Japan"]

population = [1384, 1296, 329, 262, 208, 207, 203, 159, 142, 126]

plt.subplot(1, 2, 1)
plt.bar(countries, population)
plt.xlabel("Country")
plt.ylabel("Population in Millions")
plt.title("Top 10 Most Populous Countries")
plt.xticks(rotation=90)

plt.subplot(1, 2, 2)
plt.pie(population, labels=countries, autopct="%1.1f%%")
plt.title("Population Percentage by Country")

plt.tight_layout()
plt.show()

# --------------------------------------
# Problem 5 - Aircraft Mean Values Plots
# Calculate yearly aircraft means
# --------------------------------------

aircraft_data = np.genfromtxt(
	"data/aircrafts.csv",
    	delimiter=",",
    	skip_header=1,
    	usecols=(1, 2)
)

start_year = 2010
months_per_year = 12
number_of_years = len(aircraft_data) // months_per_year

years = []
arrival_means = []
departure_means = []

for i in range(number_of_years):
	start_index = i * months_per_year
	end_index = start_index + months_per_year

	yearly_data = aircraft_data[start_index:end_index]

	average_arrivals = np.mean(yearly_data[:, 0])
	average_departures = np.mean(yearly_data[:, 1])

	year = start_year + i

	years.append(year)
	arrival_means.append(average_arrivals)
	departure_means.append(average_departures)

plt.subplot(1, 2, 1)
plt.plot(years, arrival_means, label="Arrivals")
plt.plot(years, departure_means, label="Departures")
plt.xlabel("Year")
plt.ylabel("Mean Value")
plt.title("Aircraft Mean Values Line Plot")
plt.legend()

plt.subplot(1, 2, 2)
plt.bar(years, arrival_means, label="Arrivals")
plt.bar(years, departure_means, label="Departures")
plt.xlabel("Year")
plt.ylabel("Mean Value")
plt.title("Aircraft Mean Arrivals Bar Plot")
plt.legend()

plt.tight_layout()
plt.show()
