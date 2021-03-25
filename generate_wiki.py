import pandas as pd
import os


def touch(path):
    with open(path, 'a'):
        os.utime(path, None)

taxo = pd.read_csv('./ttaxo_v0.6.csv')

distinct_assets=0
for i,row in taxo.iterrows():
    #print(row['Level 1'].replace(' ','-'))
    foldername = row['Level 1'].replace(' ','-')
    assetname=row['Level 2'].replace(' ','-')
    filepath= foldername+'/'+assetname+'.md'

    if not os.path.exists(filepath):
        touch(filepath)
        print('New file created '+assetname+'.md')
        distinct_assets=distinct_assets+1
    # if i==3:
    #     break
