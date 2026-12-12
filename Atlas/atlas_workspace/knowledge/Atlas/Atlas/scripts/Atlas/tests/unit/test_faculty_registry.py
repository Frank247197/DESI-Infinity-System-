from atlas_workspace.knowledge.faculty_registry import FacultyRegistry


def test_faculty_registry_version():
    reg = FacultyRegistry()
    assert reg.version == "v6.2.0"
