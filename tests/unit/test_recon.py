import pytest
from smart_backup.recon import scan_disks

def test_scan_disks_returns_list():
    """Check if scan_disks returns a list of disks."""
    disks = scan_disks()
    assert isinstance(disks, list)
    assert len(disks) > 0
