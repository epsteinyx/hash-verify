# Universal Checksum Calculator (hash-verify.py)

A smart, interactive terminal-based utility written in Python for verifying file integrity. The tool automatically detects hashing algorithms based on input size, processes large files efficiently using chunked binary reading, reads checksum files directly, and provides bold, color-coded results for a seamless terminal experience.

## 🚀 Features

* **Smart Algorithm Detection:** Automatically identifies whether the provided hash is **SHA-256**, **MD5**, or **SHA-1** by checking the string length.
* **Checksum File Support:** Instead of copying raw text, you can pass or drag-and-drop a `.sha256`, `.md5`, or `.sha1` verification file. The script will automatically parse it and extract the target hash.
* **RAM-Optimized Processing:** Reads files in small binary blocks (4096 bytes), allowing you to check massive files (like multi-gigabyte Linux ISOs) without filling up your system memory.
* **Bold ANSI Color Schemes:** Visually striking bold green and bold red output for instant "Result" recognition.
* **Persistent Interactive Loop:** Keeps running so you can verify multiple files or hashes in a single terminal session.

## 📋 Requirements

* **Operating System:** Linux (Linux Mint, Ubuntu, Arch, etc.), macOS, or any Unix-like terminal that supports ANSI colors.
* **Python Version:** Python 3.6 or higher (uses native standard libraries only).

## 🛠️ Installation & Setup

1. **Open your Terminal** (`Ctrl + Alt + T` in Linux Mint).
2. **Navigate to the directory** where your script is saved (e.g., your Desktop or a dedicated code folder):
   ```bash
   cd ~/Desktop
