from Models.SolarData import SolarData
from Models.GeoData import GeoData
import psycopg2
import pandas as pd


class SolarDataDb:
    def __init__(self, dburl:str):
        '''
        1. Opens connection to the database with dburl from the ALmanac_2
        2. If the connections fails. It will throw and error.
        '''
        try:
            self.conn = psycopg2.connect(dburl)
        except Exception as e:
            print( "Failed to connect to database.")
            raise e

    def getcity(self, geo:GeoData) -> int:
        '''
        1. Tries to insert city name, longitude and latitude into the city table. 
        2. ON CONFLICT secures that one city that already exists never gets duplicated.
        3. DO UPDATE SET city name updates the city name which with the duplicate only for us to retrieve the id.
           If we were to use DO NOTHING, no id would be returned.  
        4. Fethes the row and saves as city_id. 
        5. If failed, it does a rollback.
        '''
        try:
            with self.conn.cursor() as cursor:
                cursor.execute('''
                INSERT INTO city (city_name, lat, lon)
                VALUES (%s, %s, %s)
                ON CONFLICT (city_name, lat, lon)
                DO UPDATE SET city_name = EXCLUDED.city_name
                RETURNING id''', (geo.city, geo.lat, geo.lon)
                )
                row = cursor.fetchone()
                if row is None:
                    raise RuntimeError (f"Couldnt get id for {geo.city}")
                else:
                    city_id:int = row[0]

            self.conn.commit()
            return city_id
                
        except Exception:
            self.conn.rollback()
            raise


    def insert(self, city_id:int, solar:SolarData):
        '''
        1. Inserts a new row with solardata columns.
        2. ON CONFLICT (city_id, date) DO NOTHING secures that no duplicates gets inserted.
        3. Commits to the database.
        4. If there is an error, then do a rollback.

        '''
        try:
            with self.conn.cursor() as cursor:
                cursor.execute('''
                INSERT INTO solar_day (city_id, date, sunrise, sunset, day_length_seconds, sunrise_azimuth, solar_noon_altitude, moon_illumination)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (city_id, date) DO NOTHING
                ''', (city_id, solar.date, solar.sunrise, solar.sunset,
                solar.daylen_seconds, solar.sunrise_azimuth,
                solar.solar_noon_altitude, solar.moon_illumination)
            )
            self.conn.commit()
        except Exception as e:
            self.conn.rollback()
            raise


    def retrieve(self, cities: list[str] ) -> pd.DataFrame:
        '''
        1. Start with writing SQL code. Using aliases. Selects all parameters. Joins city and solar day tables.
        Where city_name = any of input parameters cities. Then sorting on cityname, then date.
        2.Excecutes sql and inserts city lowercase into Any. 
        3.Scripts to add column names to the DataFrame.
        
        '''
        sql:str = '''
            SELECT c.city_name AS city, s.date, s.sunrise, s.sunset, 
            s.day_length_seconds, s.sunrise_azimuth, s.solar_noon_altitude, s.moon_illumination
            FROM solar_day AS s
            JOIN city AS c on c.id = s.city_id
            WHERE lower(c.city_name) = Any(%s)
            ORDER BY c.city_name, s.date
            '''
        try:
            #Need to match lowercase, ex oslo vs Oslo.
            with self.conn.cursor() as cursor:
                cursor.execute(sql, ([c.lower() for c in cities],))
                column_names = cursor.description
                if column_names is None:
                    raise SystemExit("The query didnt return any results.")
                
                columns:list[str] = []
                for col in column_names:
                    columns.append(col[0])
                rows = cursor.fetchall()

        except Exception:
            self.conn.rollback()
            raise
        return pd.DataFrame(rows, columns=columns)
    

    def close(self) -> None :
        self.conn.close()


                



        
