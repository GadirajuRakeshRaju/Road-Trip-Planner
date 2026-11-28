"""Entry point for Road Trip Stop Planner (Project #60)."""

from __future__ import annotations

import argparse
from pathlib import Path

from planner.engine import RoadTripEngine
from planner.exporter import export_all_formats
from planner.storage import bulk_import_file, load_stops_json, save_stops_json
from planner.ui_cli import display_paginated_stops, run_cli


def run_automated_demo(base_dir: Path) -> None:
    """Execute a non-interactive end-to-end demonstration of all core & stretch features."""
    data_dir = base_dir / "data"
    export_dir = base_dir / "exports"
    runtime_path = data_dir / "stops.json"

    print("=== ROAD TRIP STOP PLANNER: AUTOMATED DEMO ===")
    stops, status = load_stops_json(data_dir / "sample_data.json")
    print(f"[1] Storage Load: {status.message}")

    engine = RoadTripEngine(stops)
    save_stops_json(engine.stops, runtime_path)
    print(f"[2] Persisted {len(engine.stops)} stops to {runtime_path}")

    delta = engine.optimize_progressive_route()
    print(f"[3] Progressive Route Optimization jump delta: {delta:+.1f} km")

    summary = engine.compute_summary()
    print(
        f"[4] Executive Summary: {summary.total_stops} stops | "
        f"{summary.total_distance_km:,.1f} km | {summary.total_hours:,.1f} h | "
        f"Avg Pace {summary.avg_pace_kmh:.1f} km/h | Warnings: {summary.warning_count}"
    )

    legacy_csv = data_dir / "legacy_import_test.csv"
    if legacy_csv.exists():
        updated, result = bulk_import_file(legacy_csv, engine.stops)
        engine.stops = updated
        print(
            f"[5] Bulk Import ({legacy_csv.name}): "
            f"{result.imported_count} imported, {result.rejected_count} rejected"
        )

    exported = export_all_formats(engine, export_dir)
    print("[6] Exported Reports:")
    for path in exported:
        print(f"    - {path}")

    display_paginated_stops(engine, subset=engine.stops[:10], title="TOP 10 OPTIMIZED STOPS")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Road Trip Stop Planner - LocalImpact Challenge (Project #60)"
    )
    parser.add_argument(
        "--gui",
        action="store_true",
        help="Launch optional Tkinter GUI instead of terminal menu",
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run a non-interactive end-to-end demo and export reports",
    )
    args = parser.parse_args()

    base_dir = Path(__file__).resolve().parent
    if args.demo:
        run_automated_demo(base_dir)
    elif args.gui:
        from planner.ui_gui import launch_gui
        launch_gui(base_dir)
    else:
        run_cli(base_dir)


if __name__ == "__main__":
    main()
