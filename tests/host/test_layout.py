import pathlib
import unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
REQUIRED = ('build', 'kernel/config', 'kernel/patches', 'android/hal', 'android/aidl', 'android/sepolicy', 'android/init', 'android/system-services', 'device/common', 'compatibility/cts', 'compatibility/vts', 'tools', 'tests/host', 'docs')
class RepositoryLayoutTests(unittest.TestCase):
    def test_required_directories_exist(self):
        missing = [p for p in REQUIRED if not (ROOT / p).is_dir()]
        self.assertEqual(missing, [], f'Missing required directories: {missing}')
    def test_entrypoints_exist(self):
        for name in ('README.md', 'Makefile', 'docs/ARCHITECTURE.md', 'docs/STATUS.md'):
            with self.subTest(path=name):
                self.assertTrue((ROOT / name).is_file(), f'Missing {name}')
if __name__ == '__main__':
    unittest.main()
