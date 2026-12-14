# Smart Backup CLI

Intelligent, AI-assisted CLI tool for Linux backup management (Restic + Python).

## 🎯 About the Project
This tool aims to simplify the creation of secure, encrypted, and deduplicated backups for Linux systems. It is designed for beginners who need a simple `git`-like interface but with a robust engine under the hood.

## 🛠️ Project Status
Work in Progress (WIP). Currently working on the disk scanning module (recon).

## 📚 Developer Documentation
Requirements, architecture, and the project plan can be found in the [`specs/`](specs/spec.md) directory.

## 🚀 Getting Started (Developers)
1. Clone the repository.
2. Create a virtual environment: `python3 -m venv venv`
3. Activate the environment: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`

## 🗺️ Roadmap & Limitations
- **Current phase (MVP)**: Focus on local and external USB drives.
- **Future plans**: Add support for remote backends (SFTP, S3, Backblaze B2) and cloud storage providers.
- **Cross-platform**: While initially targeting Linux, the architecture is designed to be easily portable to macOS and Windows (WSL).

### Prerequisites
- `restic` (backup engine) - install via `sudo apt install restic` on Debian/Ubuntu.
- Python 3.10+
