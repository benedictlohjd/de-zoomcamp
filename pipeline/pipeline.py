import sys
import pandas as pd

month = int(sys.argv[1])

df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})
df['Month'] = month
print(df.head())

df.to_parquet(f'output_{month}.parquet', index=False)

print(f"Pipeline module loaded successfully. Month={month}")