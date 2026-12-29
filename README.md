<h1 align="center">AutoClip</h1>

<p align="center">Find likely scene cuts in a video and export the segments as MP4 files.</p>

<p align="center">
  <a href="#try-the-sample">Try the sample</a> ·
  <a href="#tune-the-cuts">Tune the cuts</a> ·
  <a href="LICENSE">MIT + NO CLAUDE (MITNC-1.0)</a>
</p>

AutoClip samples video frames with OpenCV and marks a cut when the change between sampled frames crosses a threshold. It writes a JSON timeline with start and end times in seconds. Add `--export` to turn those time ranges into separate files.

## Small source package

Run `python scripts/package.py` in a checkout to build `dist/autoclip-source.zip`. It includes the CLI, license, instructions and dependency list. The sample video stays in the repository. To use the small package, extract it, enter `autoclip`, install the dependencies with `python -m pip install -r requirements.txt`, then run `python -m autoclip.main --input /path/to/video.mp4`. Exporting MP4 clips also requires FFmpeg.

## Try the sample

From the repository root, set up a Python environment and run AutoClip on the included video.

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m autoclip.main --input examples/input_videos/sample.mp4 --out clips.json
```

To export the segments, put FFmpeg on your PATH. The exporter uses `libx264` for video and `aac` for audio.

```sh
python -m autoclip.main --input examples/input_videos/sample.mp4 --out clips.json --export
```

The MP4 files go to `examples/outputs/` by default, with names like `clip_000_0.00-2.00.mp4`. Use `--outdir` to change the folder or `--prefix` to replace `clip` in the filenames.

**Running again?** AutoClip refuses to write the timeline or a clip over the input video, even through a link. Other files with matching names are overwritten. To keep a previous run, choose a new `--out` path and a new `--outdir` or `--prefix`.

## Tune the cuts

| Option | What it changes |
| --- | --- |
| `--threshold 35` | Raises the change needed to mark a cut. The default is `30`. |
| `--sample-fps 3` | Compares roughly three frames per second (the default). Higher values can narrow the interval between detected cuts. |
| `--min-clip-sec 1.5` | Drops segments shorter than 1.5 seconds. The default is one second. |

The detector compares frame brightness changes. Flashes and fast camera motion can also register as cuts.
