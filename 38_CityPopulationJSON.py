# 38_CityPopulationJSON.py
# Description: Saves city populations to cities.json, loads and displays them, and adds a new city
# Author: Kushal Karre
# Date: 2026-12-27

'''
Create a Python dictionary of 3 cities and their populations. Save it to
"cities.json"
1. Then load the JSON and print each city and its population.
2. Ask the user for a new city & its population - update this info in the json
file.
'''

import json

dict_cities_population ={ "Pune" : "1000",
                           "Dab" : None,
                           "Sec" : "20_000"
                        }

json_cities_population = json.dumps(dict_cities_population)

with open("cities.json","w") as json_file :
    json_file.write(json_cities_population)

with open("cities.json","r") as json_file :
    dict_cities_population = json.load(json_file)

city = input("Enter a new city: ").strip()
population = int(input("Enter its population: "))

dict_cities_population[city] = population

with open("cities.json", "w", encoding="utf-8") as json_file:
    json_cities_population = json.dumps(dict_cities_population)
    json_file.write(json_cities_population)















