#pandas

#create series
'''import pandas as pd
a = pd.Series([10, 20, 30, 40, 50])
print(a)'''

#create dataframe
'''import pandas as pd
data = {
    "Name": ["Ram", "Sam", "Ravi"],
    "Age": [20, 21, 22]
}
df = pd.DataFrame(data)
print(df)'''

#display column names
'''import pandas as pd
data = {
    "Name": ["Ram", "Sam"],
    "Marks": [80, 90]
}
df = pd.DataFrame(data)
print(df.columns)'''

#max and min
'''import pandas as pd
data = {
    "Marks": [80, 90, 70]
}
df = pd.DataFrame(data)
print("Maximum:", df["Marks"].max())
print("Minimum:", df["Marks"].min())'''

#count rows and columns
'''import pandas as pd
data = {
    "Name": ["Ram", "Sam", "Ravi"],
    "Marks": [80, 90, 70]
}
df = pd.DataFrame(data)
print(df.shape)'''
