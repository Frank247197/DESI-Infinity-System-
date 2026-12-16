import zipfile
from desi_resource_intelligence.backup import create_catalogue_backup

def test_backup_contains_catalogue_file(tmp_path):
    source = tmp_path / "source"
    source.mkdir()
    (source / "catalogue.json").write_text("[]")
    backup = create_catalogue_backup(source, tmp_path / "backup.zip")
    with zipfile.ZipFile(backup) as archive:
        assert "catalogue.json" in archive.namelist()
