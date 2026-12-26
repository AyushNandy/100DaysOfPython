import pandas
data = pandas.read_csv("weather_data.csv")
print(data)
temp_list = data["temp"].to_list()
# We can use it to get the amount of the length of the temperature
print(len(temp_list))

# We can also get the average temperature
print(data["temp"].mean())

# Getting the minimum and maximum temperatures
print(data["temp"].min())
print(data["temp"].max())

#Get data in columns
print(data["condition"])
# It can also be converted into attributes
print(data.condition)

# I can even print out certain rows
print(data[data.day == "Monday"])
print(data[data.temp == data.temp.max()])

