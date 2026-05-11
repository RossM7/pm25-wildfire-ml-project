from pathlib import Path
import xarray as xr
import pandas as pd


def load_dataset(data_dir="data"):
    """
    input: path to data folder
    output: dataframe that includes all features and targets
    """


    data_dir = Path(data_dir)

    features_ds = xr.open_dataset(data_dir / "features.nc4", engine="netcdf4")
    target_ds = xr.open_dataset(data_dir / "ground_truth.nc4", engine="netcdf4")
    binfire_ds = xr.open_dataset(data_dir / "binary_fire.nc4", engine="netcdf4")
    distfire_ds = xr.open_dataset(data_dir / "dist_to_fire.nc4", engine= "netcdf4")
    ds = xr.merge([features_ds, binfire_ds, distfire_ds, target_ds])  
    df = ds.to_dataframe().reset_index().dropna()
    df["year"] = pd.to_datetime(df["time"]).dt.year


    return df



    