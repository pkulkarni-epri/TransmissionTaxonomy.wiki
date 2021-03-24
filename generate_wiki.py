import pandas as pd
import os


def touch(path):
    with open(path, 'a'):
        os.utime(path, None)

taxo = pd.read_csv('./ttaxo_v0.6.csv')

for i,row in taxo.iterrows():
    print(row)
    if i==3:
        break
