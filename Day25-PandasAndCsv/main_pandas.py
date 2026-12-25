import pandas
data = pandas.read_csv("weather_data.csv")
print(data)
temp_list = data["temp"].to_list()
# We can use it to get the amount of the length of the temperature
print(len(temp_list))
# We can also get the average temperature
print(data["temp"].mean())

#Get data in coloumns
print(data["condition"])
print(data.condition)

# I can even print out certain rows
print(data[data.day == "Monday"])

