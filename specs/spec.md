# Smart Backup CLI - Specification

## Project Goal
To create a universal, easy-to-use CLI (Command Line Interface) tool for Linux that helps beginners and developers safely create backups.

## Main Assumptions
- Built with Python 3 (OOP, async).
- Backup engine based on `restic` (deduplication, encryption).
- Interface inspired by `git` (e.g., `backup init`, `backup run`).
- Using Spec-Driven Development and TDD (Test-Driven Development).

## Milestones
1. **Recon**: Scan the system for available disks and partitions.
2. **Init**: Initialize a backup repository on an external drive.
3. **Run**: Execute backups for specified directories.
4. **Restore & List**: Restore and list snapshots.
