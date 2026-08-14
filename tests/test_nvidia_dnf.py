import importlib.util
import os
import unittest

# Load nvidia-dnf.py as a regular module despite the hyphen in its filename.
_plugin_path = os.path.join(
    os.path.dirname(__file__), os.pardir, 'nvidia-dnf.py'
)
_spec = importlib.util.spec_from_file_location('nvidia_dnf', _plugin_path)
nvidia_dnf = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(nvidia_dnf)


class TestRemoveReleaseDist(unittest.TestCase):
    def test_strip_distribution_tag(self):
        self.assertEqual(nvidia_dnf.remove_release_dist('5.el8'), '5')

    def test_preserve_release_without_dot(self):
        # No distribution tag present; the release must be returned unchanged.
        self.assertEqual(nvidia_dnf.remove_release_dist('5'), '5')

    def test_empty_string(self):
        # Empty release is valid input and must not raise or mutate.
        self.assertEqual(nvidia_dnf.remove_release_dist(''), '')

    def test_strip_last_segment_with_multiple_dots(self):
        # Only the final distribution segment should be removed.
        self.assertEqual(nvidia_dnf.remove_release_dist('5.1.el8'), '5.1')


