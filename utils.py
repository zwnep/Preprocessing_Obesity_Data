import numpy
import random
import pandas


def introduce_nans(df: pandas.DataFrame,
                   row_ratio: float,
                   ratio: float,
                   border: float=None):
    # Add NaN values to dataframe
    # Ratio_rows: Ratio of rows that will be nanned
    # Ratio: Ratio of the number of nans that will be added to each row
    # Borders: The variance between min and max number of nan for each row

    if border is None:
        border = 0
    for index, row in df.iterrows():
        if random.random() < row_ratio:
            no_of_nans = int((border + ratio) * df.shape[1])
            nan_locs = random.sample(range(0, df.shape[1]), no_of_nans)
            for nan_loc in nan_locs:
                df.at[index, df.columns[nan_loc]] = numpy.nan
    return df
