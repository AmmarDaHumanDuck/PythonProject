"""Command-line interface for the perception pipeline."""

from __future__ import annotations

import argparse
import logging
from collections.abc import Sequence
from pathlib import Path

from .config import PipelineConfig, parse_source
from .pipeline import PerceptionPipeline


def build_parser() -> argparse.ArgumentParser:
    """Build and return the application argument parser."""
    parser = argparse.ArgumentParser(
        description="Real-time YOLO object tracking and spatial decisions"
    )
    parser.add_argument(
        "--source", required=True, help="camera index (for example 0) or video path"
    )
    parser.add_argument(
        "--model", default="yolo11n.pt", help="Ultralytics model name or local path"
    )
    parser.add_argument("--target", default="person", help="class used for spatial decisions")
    parser.add_argument(
        "--confidence", type=float, default=0.35, help="minimum detection confidence"
    )
    parser.add_argument(
        "--tracker", default="bytetrack.yaml", help="Ultralytics tracker configuration"
    )
    parser.add_argument("--output", type=Path, help="optional annotated MP4 output path")
    parser.add_argument("--no-display", action="store_true", help="disable the preview window")
    parser.add_argument("--max-frames", type=int, help="stop after this many frames")
    parser.add_argument(
        "--log-level", choices=("DEBUG", "INFO", "WARNING", "ERROR"), default="INFO"
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Parse CLI arguments, run the pipeline, and return a process exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)
    logging.basicConfig(level=args.log_level, format="%(levelname)s %(name)s: %(message)s")
    try:
        config = PipelineConfig(
            source=parse_source(args.source),
            model=args.model,
            target_class=args.target,
            confidence=args.confidence,
            tracker=args.tracker,
            display=not args.no_display,
            output=args.output,
            max_frames=args.max_frames,
        )
        PerceptionPipeline(config).run()
    except (RuntimeError, ValueError) as exc:
        logging.getLogger(__name__).error("%s", exc)
        return 1
    except KeyboardInterrupt:
        logging.getLogger(__name__).info("stopped by user")
    return 0
