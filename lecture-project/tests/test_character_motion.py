"""Offline regression tests: python -m unittest discover -s tests -v."""
import json
import math
from pathlib import Path
import sys
import tempfile
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import motion
import rig


class MotionTest(unittest.TestCase):
    def test_angle_limits_and_smooth_boundaries(self):
        for who in ("cat", "owl"):
            for gesture in range(4):
                # Long, short, and very short speech.
                for duration in (0.20, 0.7, 4.0, 7.2):
                    for tt in (0, duration):
                        self.assertEqual(motion.talk_pose(who, 5, tt, duration, 1, gesture),
                                         motion.idle_pose(who, 5) | {
                                             k: 0.0 for k in motion.GEST[who][gesture]
                                             if k not in motion.idle_pose(who, 5)
                                         })
                    frames = [motion.talk_pose(who, 5 + i / 30, i / 30, duration, 0.75, gesture)
                              for i in range(math.ceil(duration * 30) + 1)]
                    for pose in frames:
                        for key, limit in motion.LIMITS.items():
                            self.assertLessEqual(abs(pose.get(key, 0)), limit + 1e-6)
                        self.assertEqual(pose["root"][1], 0)
                        self.assertEqual(pose["head_dy"], 0)
                    # Small changes frame-to-frame, even for a short utterance.
                    for a, b in zip(frames, frames[1:]):
                        for key in motion.LIMITS:
                            self.assertLessEqual(abs(a.get(key, 0) - b.get(key, 0)), 5.5)

    def test_gesture_and_listening(self):
        for who, direction in (("cat", 1), ("owl", -1)):
            p = [motion.talk_pose(who, 4, 1, 4, .7, g) for g in range(4)]
            self.assertEqual(len({tuple(sorted(i.items())) for i in p}), 4)
            self.assertNotEqual(motion.idle_pose(who, 4, direction)["head"],
                                motion.idle_pose(who, 4)["head"])
            self.assertLessEqual(abs(motion.idle_pose(who, 4, direction)["head"]), 6.5)

    def test_lips_with_word_gaps_and_fast_syllables(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "w.json"
            f.write_text(json.dumps([[0.2, 0.65, "가나다라마"], [1.3, 0.8, "부엉이입니다"]]))
            n = 90
            env = np.ones(n)
            env[45:50] = 0
            track = motion.mouth_track(f, n, env)
            self.assertEqual(len(track), n)
            self.assertTrue(all(isinstance(x, str) for x in track))
            self.assertTrue(all(x == motion.CLOSED for x in track[27:37]))
            self.assertTrue(all(x == motion.CLOSED for x in track[46:50]))
            self.assertTrue(all(x == motion.CLOSED for x in track[66:]))
            self.assertGreater(len(set(track)), 1)
            for x in track:
                self.assertIn(x, set(motion.VNAME.values()) | {motion.CLOSED})
                self.assertTrue(0 < x.mix <= 1)
            silence = motion.mouth_track(f, n, np.zeros(n))
            self.assertEqual(set(silence), {motion.CLOSED})
            f.write_text("not JSON")
            self.assertEqual(len(motion.mouth_track(f, n, env[:7])), n)

    def test_original_word_timing(self):
        for i in range(4):
            file = ROOT / "audio" / "test" / f"a{i}.json"
            words = motion.read_words(file)
            self.assertTrue(words)
            n = math.ceil((words[-1][0] + words[-1][1] + .5) * 30)
            env = motion.envelope(str(file.with_suffix(".mp3")), n)
            tr = motion.mouth_track(file, n, env)
            self.assertEqual(len(tr), n)
            self.assertTrue(any(v != motion.CLOSED for v in tr))
            self.assertTrue(all(v == motion.CLOSED for v in tr[-8:]))
            pulses = motion.word_emphasis_track(file, n, env)
            self.assertEqual(pulses.shape, (n,))
            self.assertTrue(np.all((pulses >= 0) & (pulses <= 1)))

    def test_blinks_are_deterministic_and_irregular(self):
        for seed in (0.0, 1.9):
            starts, _ = motion._blink_events(seed, 4)
            gaps = np.diff(starts)
            self.assertGreater(np.std(gaps), .3)
            self.assertTrue(np.any(gaps < .7))  # double blink
            samples = [motion.blink(i / 30, seed) for i in range(9000)]
            self.assertEqual(samples, [motion.blink(i / 30, seed) for i in range(9000)])
            self.assertTrue(all(0 <= x <= 1 for x in samples))
        self.assertNotEqual(motion._blink_events(0, 0), motion._blink_events(1.9, 0))


class RigTest(unittest.TestCase):
    def test_manifest_pivots_and_rigid_transforms(self):
        for who in ("cat", "owl"):
            r = rig.Rig(who, 300)
            for gesture in range(4):
                pose = motion.talk_pose(who, 3, 1, 3, .8, gesture)
                # Legacy values may not stretch or translate detached layers.
                pose.update(breath=.2, head_dy=50)
                W = r.world(pose)
                for l in r.layers:
                    M = W[l["name"]]
                    self.assertTrue(np.allclose(M[:2, :2].T @ M[:2, :2], np.eye(2), atol=1e-8))
                    p = np.array([l["x"] + l["pivot"]["x"], l["y"] + l["pivot"]["y"], 1])
                    self.assertTrue(np.allclose(M @ p, W[l["parent"]] @ p, atol=1e-7))
                im = r.render(pose, motion.MouthFrame("A_open", motion.REST, .5), .68)
                self.assertEqual(im.shape, (r.H, r.W, 4))
                self.assertTrue(np.isfinite(im).all())
                self.assertGreater(im[..., 3].max(), 250)
                self.assertGreaterEqual(im.min(), -0.01)
                self.assertLessEqual(im.max(), 255.02)
            self.assertTrue(np.array_equal(r.render({}, None), r.render({}, motion.CLOSED)))
            self.assertFalse(np.array_equal(r.render({}, motion.CLOSED, 0), r.render({}, motion.CLOSED, 1)))


if __name__ == "__main__":
    unittest.main()
