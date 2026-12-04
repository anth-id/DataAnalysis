import pandas as pd
import calendar



class SunCalc:
    '''
    1. Makes a copy of df that is inserted into the class. This is apparently good for data integrity since the changes in the df wont affect the original.
    2. Pick out the date from the df, convert into datetime values. Otherwise we would get AttributeError: Can only use .dt accessor with datetimelike values.
    3. In our database we store day length in seconds. Now we make a convert seconds to hours and make a new column as day_len hours. 
    4. We create a new column named month. For each date in each month it assings a value 1-12 depending on the month. Ex january = 1
    '''
    def __init__(self, df: pd.DataFrame ) -> None:
        self.df: pd.DataFrame = df.copy()
        self.df["date"] = pd.to_datetime(self.df["date"])
        self.df["daylen_hours"] = self.df["day_length_seconds"]/3600
        self.df["month"] = self.df["date"].dt.month



    @staticmethod
    def month_conversion(df: pd.DataFrame) -> pd.DataFrame:
        '''
        1. Replaces the month numbers created in the __init__ function to readable month names. Ex 1 = January
        '''
        df = df.copy()
        df.index = df.index.map(lambda m: calendar.month_name[m])
        return df


    def avg_daylength_p_month(self) -> pd.DataFrame:
        '''
        1. This method makes a new DataFrame from the class innit method. It makes a pivot table on self.df and saves as df cleaned.
        2. Every city get its column, each month a row. Then we use aggfunc to get the mean on all day length hours. 
        3. Return the table with one decimal on our day length hours. 
        '''

        df_cleaned:pd.DataFrame = self.df.pivot_table(
            index="month",
            columns="city",
            values="daylen_hours",
            aggfunc="mean"
        ).round(1)
        return self.month_conversion(df_cleaned)

    def findings(self) -> list[str]:
        '''
        1. Using avg_daylength_p_month's cleaned DF.
        2. Looping through each column (city) and saves findings to variables. 
        3. Then creating a string to support our analysis in the diagram. 
        4. Findings are then saved as a summary for each city and later saved to a list. One summary for each city.
        '''
        df: pd.DataFrame = self.avg_daylength_p_month()
        findings: list[str] = []
        for city in df.columns:
            hours:pd.Series = df[city]

            longest_hours: float = hours.max()
            shortest_hours: float = hours.min()
            longest_month:str = str(hours.idxmax())
            shortest_month:str = str(hours.idxmin())
            difference:float = longest_hours - shortest_hours
            

            text_based_insight:str = (
                f"{city}: the longest days are in {longest_month} with an average day length of {longest_hours:.2} hours \n"
                f"The shortest days are in {shortest_month} with an average day length of {shortest_hours:.2} hours \n"
                f"The difference between the longest and shortest average day length is: {difference:.2} hours \n"
            )
            findings.append(text_based_insight)

        return findings
