import requests
import csv

city = input("Please select a city: ")
geo_url = (
f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
)
url = (
)

geo_data = requests.get(geo_url, timeout = 10).json()
if "results" not in geo_data:
  print("That city does not exist")
else:
  place = geo_data["results"][0]
  lat = place["latitude"]
  lon = place["longitude"]
  country = place["country"]

url = (
    "https://api.open-meteo.com/v1/forecast"
    f"?latitude={lat}&longitude={lon}"
    "&current=temperature_2m,apparent_temperature,wind_speed_10m"
)
data = requests.get(url, timeout = 10).json()
current = data["current"]
time_now = current["time"]
temp = current["temperature_2m"]
feels = current["apparent_temperature"]
wind= current["wind_speed_10m"]


print("time: " + time_now)
print("temp: " + str(temp) + " Celcius")
print("feels like: " + str(feels) + " Celcius")
print("wind: " + str(wind) + " mph")

with open("nj-weather.csv", "a", newline="", encoding="utf-8") as f:
  w=csv.writer(f)
  if f.tell()==0:
    w.writerow(["time", "temp", "feels like", "wind"])
  w.writerow([time_now, temp, feels, wind])
print("Success! Save CSV File")
