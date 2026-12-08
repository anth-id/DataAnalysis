# ALMANAC 2 

## Project purpose
Almanac 2 makes it possible for users to check the average day length per month over a full year for chosen cities. When googling you will will often find the average day length for just one month or one year.

The goal with this projects were to make it easy to compare different cities during the whole year. For example travelers who wants to find travel destinations where the days are longer or expats choosing a country to live in.

Personally this was a good way for me to dive deeper into OOP, using multiple APIs to retrieve data and also do calculations with the information recieved.

I chose this project because as someone living in the Nordics, one often wants to travel a place where the days are longer during the winter. 

Finally this program will help users to compare day lengths when choosing a destination. 


## Project overview
1. Retrieves the API key and PostgreSQL password from keyring and PostgreSQL configs from .env
2. Asks the user for inputs of one or multiple cities. With comma (,) as delimiter.
3. For each city, OpenWeatherMap API returns city, latitude and longitude as a GeoData object.
4. Latitude and longitude is sent to Sunrise-Sunset API which returns data for all days during 01-01-2026 to 31-12-2026.
5. The city is then saved into the city table and each day is saved into solar_day table.
6. All this data is then read into a DataFrame with the SolarDataDB class and retrieve method. 
7. The SunCalc class will then calculate the average daylength per month and city into a pivot table.
8. The solardata findings is then written into the terminal and shown as a line diagram.

```mermaid
flowchart TD
    A["User input: city names"] --> B["OpenWeatherMap"]
    B -->|"name, lat, lon"| C["Sunrise-Sunset API"]
    C -->|"365 days of sun and moon data"| D[("DB: city + solar_day")]
    D -->|"SQL query"| E["pandas DataFrame"]
    E --> F["Calculations"]
    F --> G["Summary printout"]
    F --> H["Line chart"]
```


## Description of APIs used in this project
### **Openweathermap Geocoding API**
OpenWeathermaps geocoding api is a tool to search for locations. It needs an API key that one can get for free on sign up: [OpenWeatherMap Geocoding API](https://openweathermap.org/api/geocoding-api)

When signing up, the API key will be activated latest 2 hours after sign up. 
For thee free plan, there is a limitation of 60 API calls per minut and 1 000 000 per month

This app uses limit 1 to only retrieve 1 city. If you were to change the limit, maximum is 5. 

### **Sunrise-Sunset API**
Sunset Sunrise provides the sun and moon data that the program is built on. For this application one the request will return data for every day of 2026 for one location.

In contrary to OpenWeatherMap API, this api doesnt require sign up or an api key.

There is no limitation, the documentation only states "reasonable request volumes". They only require attribution when using the api. 

[Sunset Sunrise API](https://sunrise-sunset.org/api)

## API parameter documentation

### OpenWeatherMap Geocoding API
API Call example:

Returns a list of dicts.

1. q = Oslo
2. limit = 1
3. appid = your API key
```
https://api.openweathermap.org/geo/1.0/direct?q={city name},{state code},{country code}&limit={limit}&appid={API key}
```
API Call response:
```json
[
  {
    "name": "Oslo",
    "local_names": { "en": "Oslo", "no": "Oslo" },
    "lat": 59.9133301,
    "lon": 10.7389701,
    "country": "NO"
  }
]
```
### Sunset - Sunrise API.
API Call example:
1. lat = 59.9133301 (From OpenWeatherMap API)
2. lng = 10.7389701 (From OpenWeatherMap API)
3. date_start = 2026-01-01
4. date_end = 2026-12-31

```
https://api.sunrise-sunset.org/v2?lat={lat}&lng={lon}&date_start={date_start}&date_end={date_end}
```

API Call response:

Returns a dict with a list of dicts, where each dict is a day.
```json
{
  "tzid": "Europe/Oslo",
  "lat": 59.9133301,
  "lng": 10.7389701,
  "days": [
    {
      "date": "2026-01-01",
      "sunrise": "2026-01-01T09:18:29+01:00",
      "sunset": "2026-01-01T15:22:57+01:00",
      "day_length": 21868,
      "sun_status": "normal",
      "solar_position": {
        "sunrise_azimuth": 138.94,
        "solar_noon_altitude": 7.11
      },
      "moon_phase": "Waxing Gibbous",
      "moon_illumination": 94.2
    }
  ]
}
```
## Virtual Environment setup
It is important that you create a virtual environment so there wont be any conflicts with other packages and we make sure that this application will run on your machine.

Clone the repository. Then enter the folder arbeidskrav_2. With the following commands. 

```
git clone https://github.com/anth-id/DataAnalysis.git
cd DataAnalysis/Arbeidskrav_2
```
Create and activate your virtual environment
```
python -m venv .venv
.venv\Scripts\activate
```
When the environment is active. (.venv) is shown at the start of the terminal line.


## Requirements
To be able to run the program. After you've activated the Virtual Environment. Install the dependencies and run the program with the following commands. 

```
pip install -r requirements.txt
```

## Instructions for running the application
### Installing PostgreSQL and set up the database.
PostgreSQL
1. Download the PostgreSQL [here](https://www.postgresql.org/download/).
2. Choose a password for the postgres user during the installation.

Create a database and tables. 
1. Go to PgAdmin and create a new database. 
2. Open the terminal with Alt+shift+Q and open the file explorer with Alt+O. Then open postgreSQL/schema_city_sun.sql from this repository to create the needed tables.


### Configuration of database
Configure .env
1. Create a .env file and copy the template called .env-example.
2. Fill in your values.
```
PG_HOST= <your host>
PG_USER= <your database user>
PG_DATABASE= <your database name>
```
3. Add .env to .gitignore **(IMPORTANT)**



### Keyring
Database
1. Store you database password with keyring. The username must be the same as in PG_USER in your .env. Default is postgres. 
```
keyring set PostgreSQL <your database user>
```
2. Paste your password when asked for it.

Store the API key

1. If not already done. Get your API key here. [OpenWeatherMap Geocoding API](https://openweathermap.org/api/geocoding-api) 

```
keyring set openweathermap api-key
```
2. Paste your api-key when asked for it.


### Run the program
## Requirements

```
python Almanac_2.py
```


## Error handling and limitations
### Error handling
__API errors__

Mostly of the API error handling comes from this article: [ApiErrors Medium](https://medium.com/@PythonWithPurpose/python-api-error-handling-handle-errors-like-a-pro-a0da2899bf71)

The purpose is to create understandable errors for the user. 

__Database errors__

In Almanac 2. The code makes sure that all the needed parameters for the connection f string is not None. If it is none it will throw an error. 

For future improvements one could build on this and give the user an error if one of the parameters is wrong. Today one would get a psycopg2.OperationalError. 



### Limitations
1. OpenWeatherMap can fetch wrong city. Could be solved with adding country code.
2. The year is fixed to 2026. The user can only change it on the following variables.
```
START_DATE: str = "2026-01-01"
END_DATE: str = "2026-12-31"
```
3. Data is retrieved from the database by city name. So two different places with the same name but different countries will be fetched as one city. 

## Future improvements
1. **High** - Ask for country code so OpenWeatherMap avoids wrong city. One could do it with sending the q parameter as city name, country code instead of only city.
2. **Medium** - Used stored data before calling the sunset - sunrise api. One could check if the city and year already exists in solar_day table before calling Sunrise-Sunset.
3. **Low** -  Choose the dates in the terminal as an user input.
4. **High** - Create an ApiError class to make the errors more readable.
5. **Low** - Create table city and solar_day when running the app if they dont exists already. Create a method in SolarCityDB and run it after connection in Almanac 2.



