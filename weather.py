import os
import requests
from dotenv import load_dotenv

class Weather:
    load_dotenv()
    __weather_token = os.getenv("WEATHER_API_KEY")

    def __init__(self, userCity, API_KEY = __weather_token, BASE_URL="http://api.weatherapi.com/v1/current.json"):
        params = {
            'key': API_KEY,
            'q': userCity,
        }

        response = requests.get(BASE_URL, params=params)


        json_file = response.json()
        print(json_file)

        self.country = json_file['location']['country']
        self.provinceOrState = json_file['location']['region']
        self.lattitude = json_file['location']['lat']
        self.longitude = json_file['location']['lon']
        self.timeZone = json_file['location']['tz_id']
        self.location = json_file['location']['name']
        #Weather
        self.condition = json_file["current"]['condition']['text']
        #if location is set to america
        self.wind_mph = json_file["current"]['wind_mph']
        self.wind_kph = json_file["current"]['wind_kph']
        self.tempCurrent_celsius =  json_file["current"]["temp_c"]
        self.tempCurrent_farenheit =  json_file["current"]["temp_f"]
        self.local_time = json_file["location"]['localtime']

    def getCurrentLocation(self):
        return f"The current location is: {self.location} in the {self.provinceOrState} region. In the country: {self.country}."

    def getCurrentClimate(self):
        return f"The current climate is {self.tempCurrent_celsius} degrees Celsius or {self.tempCurrent_farenheit} degrees farenheit."

newWeather = Weather("toronto")