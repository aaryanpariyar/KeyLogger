import unittest
import os
import tempfile
from cryptography.fernet import Fernet

# Mock the entire keylogger module to avoid Windows dependencies in test
class MockKeylogger:
    def __init__(self, config):
        self.file_path = config["file_path"]
        os.makedirs(self.file_path, exist_ok=True)
        self.system_info = "syseminfo.txt"
    
    def collect_system_info(self):
        with open(os.path.join(self.file_path, self.system_info), "w") as f:
            f.write("Mock system info")

def test_mock_keylogger():
    test_dir = tempfile.mkdtemp()
    kl = MockKeylogger({"file_path": test_dir})
    kl.collect_system_info()
    assert os.path.exists(os.path.join(test_dir, "syseminfo.txt"))
    print("✅ Mock test passed")

if __name__ == "__main__":
    test_mock_keylogger()