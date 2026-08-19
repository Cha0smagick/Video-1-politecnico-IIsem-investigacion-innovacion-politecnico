import kagglehub
from kagglehub import KaggleDatasetAdapter

df = kagglehub.load_dataset(
    KaggleDatasetAdapter.PANDAS,
    "rishidamarla/ufo-sightings-approx-100000",
    "ufo_sighting_data.csv",
)

print("SHAPE:", df.shape)
print("COLUMNS:", list(df.columns))
print("\nDTYPES:")
print(df.dtypes)
print("\nHEAD:")
print(df.head(3).to_string())
print("\nNULLS por columna:")
print(df.isna().sum())
print("\nSHAPE unicos:", sorted(df["shape"].dropna().unique().tolist()))
print("\nCOUNTRY unicos:", sorted(df["country"].dropna().unique().tolist()))
print("\nDURACION describe:")
print(df["duration (seconds)"].describe())
print("\nRANGO FECHAS:", df["datetime"].min(), "->", df["datetime"].max())
print("\nSTATE sample:", sorted(df["state"].dropna().unique().tolist())[:15])
