# Challenge: Create a central park census using the Pandas Module with these requirements
# We just need a table with the fur color and the amount that was present.

# Pseudocode:
# Get the length by getting the specific data point of fur color being E.g. Gray hair
# Get this into some list format into a dictionary
# Turn the dictionary into csv using the data table command

import pandas
# We imported pandas and now converted the fur color segment into a list.
data = pandas.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data_20261225.csv")
fur_list = data["Primary Fur Color"].to_list()

# Now we are getting the specific ones with the gray color and getting its length.
gray_num = len(data[data["Primary Fur Color"] == "Gray"])
print(gray_num)

# This can be repeated for the other ones
cinnamon_num = len(data[data["Primary Fur Color"] == "Cinnamon"])
print(cinnamon_num)

black_num = len(data[data["Primary Fur Color"] == "Black"])
print(black_num)

fur_dictionary = {" Fur color" : ["Gray", "Cinnamon", "Black"],
                  "Amount" : [gray_num, cinnamon_num, black_num]}

fur_table = pandas.DataFrame(fur_dictionary)
fur_table.to_csv("fur_color.csv")