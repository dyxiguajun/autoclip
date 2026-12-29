<h1 align="center">AutoClip</h1>

<p align="center">Find scene changes in a video, inspect the JSON timeline, and export MP4 clips.</p>

<p align="center">
  <a href="autoclip/main.py"><img src="https://img.shields.io/badge/Python-306998?style=flat&amp;logo=python&amp;logoColor=white" alt="Python"></a>
  <a href="autoclip/cutters/scene_cut.py"><img src="https://img.shields.io/badge/OpenCV-5145B8?style=flat&amp;logo=opencv&amp;logoColor=white" alt="OpenCV"></a>
  <a href="requirements.txt"><img src="https://img.shields.io/badge/NumPy-125A76?style=flat&amp;logo=numpy&amp;logoColor=white" alt="NumPy"></a>
  <a href="autoclip/utils/ffmpeg_export.py"><img src="https://img.shields.io/badge/FFmpeg-157342?style=flat&amp;logo=ffmpeg&amp;logoColor=white" alt="FFmpeg"></a>
</p>

<p align="center">
  <a href="#try-the-sample">Try the sample</a> ·
  <a href="#sample-output">Sample output</a> ·
  <a href="#tune-the-cuts">Tune the cuts</a> ·
  <a href="LICENSE">MIT + NO CLAUDE (MITNC-1.0)</a> ·
  <a href="#built-with">Built with</a>
</p>

The default command writes a timeline and leaves the video untouched. Add `--export` to create individual MP4 files.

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

By default, AutoClip writes MP4 files to `examples/outputs/`. With the sample and settings above, the first file is `clip_000_0.34-2.01.mp4`. The three-digit index starts at zero and the two times are seconds. Use `--outdir` to change the folder or `--prefix` to replace `clip` in the filenames.

**Running again?** AutoClip refuses to write the timeline or a clip over the input video, even through a link. Other files with matching names are overwritten. To keep a previous run, choose a new `--out` path and a new `--outdir` or `--prefix`.

## Sample output

With the default settings, the [included video](examples/input_videos/sample.mp4) produces five clips. Times are in seconds. Gaps appear where a segment falls below `--min-clip-sec`.

| Clip | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Start | 0.34 | 2.35 | 3.69 | 7.04 | 18.10 |
| End | 2.01 | 3.35 | 7.04 | 15.42 | 20.78 |

## Tune the cuts

| Option | What it changes |
| --- | --- |
| `--threshold 35` | Raises the change needed to mark a cut. The default is `30`. |
| `--sample-fps 3` | Compares roughly three frames per second (the default). Higher values can narrow the interval between detected cuts. |
| `--min-clip-sec 1.5` | Drops segments shorter than 1.5 seconds. The default is one second. |

The detector compares frame brightness changes. Flashes and fast camera motion can also register as cuts.

## Built with

| Feature | Implementation |
| --- | --- |
| Timeline | The [Python CLI](autoclip/main.py) writes JSON with start and end times for each clip. |
| Cut detection | [OpenCV and NumPy](autoclip/cutters/scene_cut.py) compare the brightness of successive grayscale samples. |
| MP4 export | The [FFmpeg exporter](autoclip/utils/ffmpeg_export.py) encodes video with `libx264` and audio with AAC. Only this step requires FFmpeg. |
