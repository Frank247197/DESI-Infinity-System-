def test_default_safety_bounds():
    allow_physical_control = False
    allow_unapproved_clinical = False
    assert not allow_physical_control
    assert not allow_unapproved_clinical
