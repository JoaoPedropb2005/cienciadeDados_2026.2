import pandas as pd
import plotly.express as px
from statsforecast.models import AutoARIMA

df = pd.read_csv ("../data/coffes_sales.csv")
df ['data'] = pd.to_datetime(df['data'])
df = df.sort_values("data")
print(df.head())