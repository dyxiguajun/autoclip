import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

from autoclip.utils.ffmpeg_export import export_clips


class OutputSafetyTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.video = self.root / "input.mp4"
        self.original = b"synthetic video bytes"
        self.video.write_bytes(self.original)
        self.clips = [{"start": 0.0, "end": 2.0}]

    def timeline(self, target):
        # Only exercise CLI output handling; no video decoder is required.
        argv = ["autoclip", "--input", str(self.video), "--out", str(target)]
        with patch.dict(sys.modules, {"autoclip.cutters.scene_cut": Mock()}), patch.object(sys, "argv", argv):
            import autoclip.main as cli
            with patch.object(cli, "detect_scene_cuts", return_value=self.clips):
                cli.main()

    def test_timeline_cannot_overwrite_source_or_alias(self):
        alias = self.root / "timeline.json"
        alias.symlink_to(self.video)
        for target in (self.video, alias):
            with self.subTest(target=target), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as error:
                    self.timeline(target)
                self.assertEqual(error.exception.code, 2)
                self.assertEqual(self.video.read_bytes(), self.original)

    def test_distinct_timeline_is_still_written(self):
        target = self.root / "timeline.json"
        self.timeline(target)
        self.assertEqual(json.loads(target.read_text()), self.clips)
        self.assertEqual(self.video.read_bytes(), self.original)

    def test_export_cannot_overwrite_source_through_hard_link(self):
        target = self.root / "clip_000_0.00-2.00.mp4"
        target.hardlink_to(self.video)
        with patch("autoclip.utils.ffmpeg_export.require_ffmpeg"), patch("subprocess.run") as run:
            with self.assertRaisesRegex(ValueError, "input video"):
                export_clips(str(self.video), self.clips, str(self.root))
            run.assert_not_called()
        self.assertEqual(self.video.read_bytes(), self.original)
