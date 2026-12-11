# import matplotlib.pyplot as plt
# import numpy as np
# import pandas as pd
# import seaborn as sb


# class DataExploreur:

#     def __init__(self):
#         pass

#     def importer_csv(self, link):
#         return pd.read_csv(link)

#     def gerer_val_vide(self, df, *columns):

#         df = df.dropna(subset=list(columns))

#         return df

#     def gerer_doublons(self, df, id):

#         df.duplicated(subset=[id]).sum()
#         df = df.drop_duplicates(subset=[id], keep="first")

#         return df 

#     def gerer_type(self, df, column, type):

#         df = df.copy()

#         if type == "int":
#             df[column] = pd.to_numeric(df[column], errors="coerce").astype("Int64")

#         elif type == "float":
#             df[column] = pd.to_numeric(df[column], errors="coerce")

#         elif type == "date":
#             df[column] = pd.to_datetime(df[column], errors="coerce")

#         elif type == "str":
#             df[column] = df[column].astype("string")

#         else:
#             raise ValueError("Type non pris en charge")

#         return df

        