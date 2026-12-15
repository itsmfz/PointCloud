<p align="center">
  <img src="docs/assets/banner.svg" alt="Point Cloud — Scan processing · Python · SciPy · Shapely" width="100%">
</p>

<p align="center"><strong>Turn raw laser readings into cross sections and inspect the resulting polygon.</strong></p>

<p align="center">
  <a href="#quick-start">Quick start</a> &nbsp;·&nbsp; <a href="#pipeline">Pipeline</a> &nbsp;·&nbsp; <a href="#example-output">Example output</a> &nbsp;·&nbsp; <a href="docs/setup.md">Setup guide</a> &nbsp;·&nbsp; <a href="Run.py">Runner</a>
</p>

---

## Example output

![Polygon generated from a scan cross section](polygon_plot.png)

The project began with Tim’s idea for making point clouds easier to inspect. Start with the [source scan](lidar_dataa.csv), then compare the [cross section](Output/crossSection.csv) with the [interpolated values](Output/interpolatedData.csv).

## Quick start

Use **Python 3 on Windows** for the existing runner. See the [illustrated setup guide](docs/setup.md) for the original editor walkthrough.

1. Install the scientific Python packages before starting the pipeline.
2. Update machine-specific file paths inside the [processing scripts](Code/) to point to your local input and output directories. Use a working copy so you can compare fresh results with the checked-in files.
3. Run the commands below from the repository root. [Run.py](Run.py) also rewrites `commands.bat` and starts a separate package installation step after processing.

```sh
python -m pip install pandas numpy scipy openpyxl matplotlib shapely pyarrow
python Run.py
```

## Pipeline

| Step | Source | Purpose |
| --- | --- | --- |
| 01 | [Clean up](Code/cleanUp.py) | Prepare the scan records for processing. |
| 02 | [Separate](Code/separation.py) | Group readings for cross-section analysis. |
| 03 | [Interpolate](Code/interpolation.py) | Estimate values between measured samples. |
| 04 | [Find minima](Code/minimum.py) | Select the points used in the section. |
| 05 | [Measure](Code/measure.py) | Construct a polygon and save the plotted result. |

If a stage fails, inspect its input paths and run it separately. The runner does not stop automatically when a child process returns an error.
