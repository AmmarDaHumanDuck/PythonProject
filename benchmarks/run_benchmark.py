"""Run a repeatable, fixed-frame pipeline benchmark."""

from __future__ import annotations

import argparse
import json

from cv_perception.config import PipelineConfig, parse_source
from cv_perception.pipeline import PerceptionPipeline


def main() -> int:
    """Run a headless benchmark and print its measured summary as JSON."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, help="video path or camera index")
    parser.add_argument("--frames", type=int, default=300, help="maximum frames to process")
    parser.add_argument("--model", default="yolo11n.pt")
    parser.add_argument("--confidence", type=float, default=0.35)
    args = parser.parse_args()
    try:
        config = PipelineConfig(
            source=parse_source(args.source),
            model=args.model,
            confidence=args.confidence,
            display=False,
            max_frames=args.frames,
        )
        summary = PerceptionPipeline(config).run()
    except (RuntimeError, ValueError) as exc:
        parser.error(str(exc))
    print(
        json.dumps(
            {
                "frames_processed": summary.frames_processed,
                "mean_inference_ms": round(summary.mean_inference_ms, 3),
                "approximate_fps": round(summary.approximate_fps, 3),
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
