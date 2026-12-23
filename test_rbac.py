
from rbac import has_permission


# Test 1: Viewer can read files
def test_viewer_read():
    assert has_permission("viewer", "read_file") is True


# Test 2: Viewer cannot send emails
def test_viewer_email():
    assert has_permission("viewer", "send_email") is False


# Test 3: Viewer cannot delete files
def test_viewer_delete():
    assert has_permission("viewer", "delete_file") is False


# Test 4: Analyst can read files
def test_analyst_read():
    assert has_permission("analyst", "read_file") is True


# Test 5: Analyst can send emails
def test_analyst_email():
    assert has_permission("analyst", "send_email") is True


# Test 6: Analyst cannot delete files
def test_analyst_delete():
    assert has_permission("analyst", "delete_file") is False


# Test 7: Admin can read files
def test_admin_read():
    assert has_permission("admin", "read_file") is True


# Test 8: Admin can send emails
def test_admin_email():
    assert has_permission("admin", "send_email") is True


# Test 9: Admin can request file deletion
def test_admin_delete():
    assert has_permission("admin", "delete_file") is True


# Test 10: Unknown role is denied
def test_unknown_role():
    assert has_permission("unknown", "read_file") is False


# Test 11: Unknown tool is denied
def test_unknown_tool():
    assert has_permission("admin", "unknown_tool") is False


# Test 12: Empty role is denied
def test_empty_role():
    assert has_permission("", "read_file") is False
