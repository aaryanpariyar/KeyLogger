# Advanced Keylogger - Educational Demonstration

**Academic Project | Ethical Hacking & Cyber Security | Programming II**

---

## Disclaimer

This software is developed **exclusively for educational and research purposes**. It demonstrates common data collection and exfiltration techniques used in cyber security studies. Use only in isolated virtual machines or authorized lab environments. Unauthorized use on systems without explicit permission is illegal and unethical.

---

## Abstract

This project implements an advanced keylogger capable of capturing keystrokes, system information, clipboard data, microphone audio, screenshots, and webcam images. The tool demonstrates data exfiltration via email and optional encryption using the Fernet symmetric cipher. It serves as a practical study of system monitoring capabilities and defensive countermeasures.

---

## Features

| Module | Description |
|--------|-------------|
| **Keystroke Logging** | Captures keyboard input with buffered writes for efficiency |
| **System Information** | Hostname, private/public IP, processor, OS details |
| **Clipboard** | Unicode and plain-text clipboard content |
| **Microphone** | Configurable duration audio recording (44.1 kHz, stereo) |
| **Screenshot** | Full-screen capture using PIL ImageGrab |
| **Webcam** | Single-frame capture from default camera |
| **Email Exfiltration** | Gmail SMTP with TLS; sends logs as attachments |
| **Encryption** | Optional Fernet encryption for sensitive logs |
| **Startup Persistence** | Optional Windows Run registry entry |

---

## System Requirements

- **Platform:** Windows only (uses `win32clipboard`, `pywin32`)
- **Python:** 3.8 or higher
- **Dependencies:** See `requirement.txt`

---

## Installation

```bash
cd key-logger
pip install -r requirement.txt
```

---

## Configuration

Create `config.json` in the project directory:

```json
{
  "email": "sender@gmail.com",
  "password": "gmail_app_password",
  "toaddr": "recipient@gmail.com",
  "encryption_key": "",
  "file_path": "C:\\temp\\logs",
  "microphone_time": 10,
  "time_iteration": 60,
  "number_of_iterations_end": 0,
  "silent": false,
  "add_to_startup": false
}
```

### Configuration Parameters

| Parameter | Description | Default |
|-----------|-------------|---------|
| `email` | Sender Gmail address | - |
| `password` | Gmail App Password (not account password) | - |
| `toaddr` | Recipient for logged data | - |
| `encryption_key` | Fernet key for log encryption; empty to disable | - |
| `file_path` | Directory for temporary logs | `C:\temp\logs` |
| `microphone_time` | Recording duration in seconds | 10 |
| `time_iteration` | Seconds per keystroke logging cycle | 60 |
| `number_of_iterations_end` | Cycles; 0 = run until ESC | 0 |
| `silent` | Suppress console output | false |
| `add_to_startup` | Register in Windows startup | false |

**Gmail Setup:** Use an [App Password](https://support.google.com/accounts/answer/185833) for SMTP authentication.

---

## Usage

Run the keylogger:

```bash
python keylogger.py
```

The program loads configuration from `config.json` and begins execution. Press **ESC** to stop (when `number_of_iterations_end` is 0). Logs are emailed at the end of each cycle and after final cleanup.

---

## Project Structure

```
key-logger/
├── keylogger.py      # Main application
├── config.json       # Runtime configuration (create from example)
├── config.json.example
├── requirement.txt   # Python dependencies
├── README.md         # This file
└── tests/            # Unit tests (if applicable)
```

---

## Methodology

1. **Initialization:** Load config, create log directory
2. **Data Collection:** System info, clipboard, microphone, screenshot, webcam
3. **Cyclic Logging:** For each iteration:
   - Listen for keystrokes (configurable duration)
   - Capture screenshot and webcam
   - Update clipboard snapshot
   - Email captures to recipient
4. **Finalization:** Send key log, encrypt and send if key provided, clean up files

---

## Dependencies

- `pynput` - Keyboard input monitoring
- `Pillow` - Screenshot capture
- `opencv-python` - Webcam access
- `sounddevice` - Microphone recording
- `scipy` - Audio file writing
- `requests` - Public IP lookup
- `pywin32` - Clipboard access (Windows)
- `cryptography` - Fernet encryption

---

## References

- [pynput documentation](https://pynput.readthedocs.io/)
- [Fernet (cryptography)](https://cryptography.io/en/latest/fernet/)
- [Gmail SMTP](https://support.google.com/mail/answer/7126229)

---

*For academic use only. Author assumes no liability for misuse.*
