# API 
import requests

# We need coordinates to get weather data
latitude = 48.85   # Paris latitude
longitude = 2.35   # Paris longitude

# Build the API URL with our parameters
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# Make the request
response = requests.get(url)
data = response.json()

type(data)
data.keys()

data["current"]["temperature_2m"]

# API is how machine communicate (via a url)
# JSON (JavaScript Object Notation) is a way to structure data

def get_weather(latitude, longitude):
    response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m")
    data = response.json()
    return data['current']['temperature_2m']

paris_temp = get_weather(48.85,2.35)
london_temp = get_weather(51.50,-0.12)
tokyo_temp = get_weather(35.68, 139.69)

print(f"Paris: {paris_temp}")
print(f"London: {london_temp}")
print(f"Tokyo: {tokyo_temp}")

# What happens - The requests lib was installed. When defining the 
# get_weather function, users need to specift 2 inputs (Al,Ld). Then 
# get function inside the request lib go to the given url and look
# for requested data in the specified altitude + longtitude pair.
# data variable asks python to return the data in json format - dict
# return argument asks for the output to be returend and kept for future use

# Because of the dict data type property, we are able to slice the information
# we need - current temp - by indexing using the keys [Current][Temp]