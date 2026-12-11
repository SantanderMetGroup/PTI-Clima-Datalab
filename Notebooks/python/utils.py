import numpy as np
import xarray

def count_longest_event(arr):
    arr = np.asarray(arr, dtype=bool)
    if not arr.any():
        return 0

    padded = np.r_[False, arr, False]
    changes = np.diff(padded.astype(int))

    starts = np.where(changes == 1)[0]
    ends = np.where(changes == -1)[0]

    return np.max(ends - starts)

def total_precipitation(da):
    return da.groupby("time.year").sum().rename({"year": "time"})

def dry_days(da):
    dd = (da <= 1).groupby("time.year").sum().rename({"year": "time"}).rename("dd")
    dd.attrs["units"] = "N° days"
    dd.attrs["long_name"] = "Dry days"

    return dd

def consecutive_dry_days(da):
    cdd = xarray.apply_ufunc(
        count_longest_event,
        (da < 1).groupby("time.year"),
        input_core_dims=[["time"]],
        output_core_dims=[[]],
        vectorize=True,
        output_dtypes=[int]).rename({"year": "time"}).rename("cdd")
    cdd.attrs["units"] = "N° days"
    cdd.attrs["long_name"] = "Consecutive dry days"

    return cdd

def consecutive_wet_days(da):
    cwd = xarray.apply_ufunc(
        count_longest_event,
        (da > 1).groupby("time.year"),
        input_core_dims=[["time"]],
        output_core_dims=[[]],
        vectorize=True,
        output_dtypes=[int]).rename({"year": "time"}).rename("cwd")
    cwd.attrs["units"] = "N° days"
    cwd.attrs["long_name"] = "Consecutive wet days"

    return cwd

def high_precipitation_days(da, n):
    rn = (da > n).groupby("time.year").sum().rename({"year": "time"}).rename(f"r{n}")
    rn.attrs["units"] = "N° days"
    rn.attrs["long_name"] = f"High precipitation days ({n})"

    return rn