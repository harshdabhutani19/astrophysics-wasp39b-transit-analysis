"""Download and visualize TESS transit photometry for WASP-39.

The script queries NASA MAST through Lightkurve, prepares PDCSAP light curves,
and saves both time-domain and phase-folded plots.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import lightkurve as lk
import matplotlib.pyplot as plt


TARGET = "WASP-39"
DEFAULT_PERIOD_DAYS = 4.0552941


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", default=TARGET, help="Target name used for the MAST query.")
    parser.add_argument(
        "--period-days",
        type=float,
        default=DEFAULT_PERIOD_DAYS,
        help="Orbital period used to phase-fold the light curve.",
    )
    parser.add_argument(
        "--epoch-btjd",
        type=float,
        default=None,
        help="Optional transit epoch in BTJD. If omitted, the minimum-flux time is used.",
    )
    parser.add_argument("--output-dir", type=Path, default=Path("figures"))
    return parser.parse_args()


def download_light_curve(target: str) -> lk.LightCurve:
    search = lk.search_lightcurve(target, mission="TESS", author="SPOC")
    if len(search) == 0:
        raise RuntimeError(f"No TESS SPOC light curves were found for {target!r}.")

    collection = search.download_all(quality_bitmask="default")
    if collection is None or len(collection) == 0:
        raise RuntimeError("MAST returned no downloadable light-curve products.")

    prepared = []
    for curve in collection:
        flux_column = "pdcsap_flux" if "pdcsap_flux" in curve.columns else curve.flux_column
        cleaned = curve.select_flux(flux_column).remove_nans().remove_outliers(sigma=5).normalize()
        prepared.append(cleaned)

    return lk.LightCurveCollection(prepared).stitch().flatten(window_length=401)


def save_plots(
    curve: lk.LightCurve,
    output_dir: Path,
    period_days: float,
    epoch_btjd: float | None,
) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)

    ax = curve.scatter(s=2, alpha=0.65, color="#3569a8")
    ax.set_title("WASP-39: normalized TESS light curve")
    ax.set_xlabel("Time (BTJD)")
    ax.set_ylabel("Normalized flux")
    plt.tight_layout()
    plt.savefig(output_dir / "wasp39_tess_light_curve.png", dpi=220)
    plt.close()

    epoch = epoch_btjd if epoch_btjd is not None else float(curve.time.value[curve.flux.argmin()])
    folded = curve.fold(period=period_days, epoch_time=epoch)
    ax = folded.scatter(s=5, alpha=0.65, color="#7b2cbf")
    ax.set_title(f"WASP-39b phase-folded transit (P = {period_days:.4f} days)")
    ax.set_xlabel("Phase time (days)")
    ax.set_ylabel("Normalized flux")
    plt.tight_layout()
    plt.savefig(output_dir / "wasp39b_phase_folded_transit.png", dpi=220)
    plt.close()


def main() -> None:
    args = parse_args()
    light_curve = download_light_curve(args.target)
    save_plots(light_curve, args.output_dir, args.period_days, args.epoch_btjd)
    print(f"Analyzed {len(light_curve):,} observations; figures saved to {args.output_dir.resolve()}")


if __name__ == "__main__":
    main()
