# Foundation: CSV's stand for Comma Seperated Value list which stores tabular data
# Challenge: Create a list containing the values of the CSV file
import csv

with open("weather_data.csv", mode="r") as weather_file:
    # This allows us to have an object which we can loop
    data = csv.reader(weather_file)
    # Next challenge: Get the temperature of the file. and print it
    temperatures = []
    for row in data:
        if row[1] != "temp":
            temperatures.append(int(row[1]))
    print(temperatures)
