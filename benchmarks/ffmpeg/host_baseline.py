#!/usr/bin/env python3
"""Read-only FFmpeg host baseline. Native Android measurements MUST be run separately."""
import argparse
import hashlib
import json
import platform
import shutil
import statistics
import subprocess
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path


def run(cmd):
    return subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)


def timed(cmd, count):
    results = []
    for _ in range(count):
        start = time.perf_counter_ns()
        run(cmd)
        results.append(round((time.perf_counter_ns() - start) / 1e6, 3))
    sorted_results = sorted(results)
    p95_idx = (len(sorted_results) - 1) * 0.95
    lo = int(p95_idx)
    hi = min(lo + 1, len(sorted_results) - 1)
    p95 = sorted_results[lo] + (sorted_results[hi] - sorted_results[lo]) * (p95_idx - lo)
    return {
        "runs_ms": results,
        "median_ms": round(statistics.median(results), 3),
        "p95_ms": round(p95, 3),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, help="Report JSON path")
    parser.add_argument("--runs", type=int, default=7)
    args = parser.parse_args()
    if args.runs < 5:
        raise SystemExit("Require at least five runs")
    for executable in ("ffmpeg", "ffprobe"):
        if not shutil.which(executable):
            raise SystemExit("MISSING_TOOL: " + executable)
    with tempfile.TemporaryDirectory(prefix="engines_ffmpeg_pilot_") as folder:
        root = Path(folder)
        video = root / "synthetic.mp4"
        preview = root / "preview.jpg"
        run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
             "-f", "lavfi", "-i", "testsrc2=size=640x360:rate=30",
             "-t", "5", "-c:v", "libx264", "-preset", "veryfast",
             "-pix_fmt", "yuv420p", str(video)])
        probe = ["ffprobe", "-v", "error", "-show_entries",
                 "format=duration,size:stream=codec_name,width,height",
                 "-of", "json", str(video)]
        thumbnail = ["ffmpeg", "-hide_banner", "-loglevel", "error",
                     "-y", "-ss", "2", "-i", str(video), "-frames:v", "1",
                     str(preview)]
        metadata = json.loads(run(probe).stdout)
        assert any(s.get("codec_name") == "h264" for s in metadata.get("streams", [])), metadata
        probe_results = timed(probe, args.runs)
        thumb_results = timed(thumbnail, args.runs)
        if not preview.is_file() or preview.stat().st_size == 0:
            raise SystemExit("THUMBNAIL_OUTPUT_MISSING")
        report = {
            "status": "HOST_FFMPEG_ONLY_NOT_ANDROID_COMPARATIVE",
            "created_utc": datetime.now(timezone.utc).isoformat(),
            "host": platform.platform(),
            "architecture": platform.machine(),
            "ffmpeg_version": run(["ffmpeg", "-version"]).stdout.splitlines()[0],
            "ffprobe_version": run(["ffprobe", "-version"]).stdout.splitlines()[0],
            "fixture": {
                "description": "generated testsrc2, 640x360, 30 fps, 5 s, libx264 veryfast",
                "sha256": hashlib.sha256(video.read_bytes()).hexdigest(),
                "bytes": video.stat().st_size,
                "metadata": metadata,
            },
            "preview_bytes": preview.stat().st_size,
            "probe": probe_results,
            "thumbnail": thumb_results,
            "limitations": [
                "Host executable spawn time included",
                "No Android MediaMetadataRetriever timing measured",
                "No Android FFmpeg binary or AAB/APK delta measured",
                "No RAM, energy or physical device evidence",
                "Different machines or platforms must never be treated as head-to-head",
            ],
        }
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({key: report[key] for key in ("status", "ffmpeg_version", "probe", "thumbnail")}, indent=2))


if __name__ == "__main__":
    main()
