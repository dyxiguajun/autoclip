import unittest
from unittest.mock import Mock, patch

import numpy as np

from autoclip.cutters import scene_cut


class SamplingTests(unittest.TestCase):
    def test_skipped_frames_are_not_retrieved(self):
        cap = Mock()
        cap.get.side_effect = [4.0, 8.0]
        cap.grab.side_effect = [True] * 8 + [False]
        cap.retrieve.side_effect = [
            (True, np.full((8, 8, 3), level, dtype=np.uint8)) for level in (0, 255)
        ]
        with patch.object(scene_cut.cv2, "VideoCapture", return_value=cap):
            result = scene_cut.detect_scene_cuts("sample", sample_fps=1)
        self.assertEqual([(c["start"], c["end"]) for c in result], [(0, 1), (1, 2)])
        self.assertEqual(cap.retrieve.call_count, 2)
        cap.release.assert_called_once()

    def test_capture_is_released_if_backend_raises(self):
        cap = Mock()
        cap.get.side_effect = [30, 1]
        cap.grab.side_effect = RuntimeError("decoder error")
        with patch.object(scene_cut.cv2, "VideoCapture", return_value=cap):
            with self.assertRaises(RuntimeError):
                scene_cut.detect_scene_cuts("sample")
        cap.release.assert_called_once()
