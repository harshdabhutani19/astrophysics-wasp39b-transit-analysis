# WASP-39b Transit Analysis with TESS

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![TESS](https://img.shields.io/badge/Data-TESS-5C2D91)](https://tess.mit.edu/)
[![MAST](https://img.shields.io/badge/Archive-NASA%20MAST-0B3D91)](https://mast.stsci.edu/)

A reproducible transit-photometry workflow for retrieving, cleaning, visualizing, and phase-folding TESS observations of the exoplanet host star WASP-39.

## Project objective

This project examines periodic brightness changes associated with WASP-39b transits. It demonstrates the core stages of a light-curve analysis: archive search, quality filtering, normalization, detrending, phase folding, and visualization.

## Workflow

1. Query NASA's MAST archive for TESS light curves of WASP-39.
2. Download available SPOC products and select PDCSAP flux.
3. Remove invalid points and outliers, then normalize and flatten the light curve.
4. Fold the observations on the configured orbital period.
5. Save full-light-curve and phase-folded figures for interpretation.

## Repository structure

```text
.
|-- src/
|   `-- wasp39b_transit_analysis.py
|-- figures/                 # Generated plots
|-- requirements.txt
|-- LICENSE
`-- README.md
```

## Run locally

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python src/wasp39b_transit_analysis.py
```

The script retrieves observations from MAST at runtime and writes figures to `figures/`. Its default period, **4.0552941 days**, follows the exo.MAST system summary. Use `--period-days` or `--epoch-btjd` to reproduce an analysis with updated ephemeris values.

## Tools

- Python, Lightkurve, Astropy
- NumPy, Pandas, Matplotlib
- TESS and NASA MAST

## Interpretation and limitations

Transit photometry measures relative brightness, so the resulting plots support transit detection and characterization rather than a standalone atmospheric conclusion. Data gaps, instrumental systematics, stellar variability, and ephemeris choice can affect the folded signal. Follow-up spectroscopy and a formal transit model are appropriate next steps.

## References

- [WASP-39b system summary — exo.MAST](https://exo.mast.stsci.edu/exomast_planet.html?planet=WASP-39b)
- [WASP-39 b overview — NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/overview/WASP-39%20b)
- [TESS data at MAST](https://archive.stsci.edu/missions-and-data/tess)

## Author

Harshda Bhutani — B.Sc. Physical Sciences (Major in Physics), University of Delhi
