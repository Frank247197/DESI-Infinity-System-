"""ATLAS core verification tests."""

import tempfile
import unittest

from storage import Storage
from registry import ProjectRegistry, LabRegistry
from continuity import ContinuityEngine
from algorithms import bubble_sort, binary_search
from compute import calculate_gc_content
from security import AccessController


class ATLASTests(unittest.TestCase):

    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.storage = Storage(self.directory.name)

    def tearDown(self):
        self.directory.cleanup()

    def test_storage(self):
        self.storage.save("test", {"value": 10})
        self.assertEqual(self.storage.load("test")["value"], 10)

    def test_sorting(self):
        self.assertEqual(bubble_sort([4, 2, 1]), [1, 2, 4])

    def test_search(self):
        self.assertEqual(binary_search([1, 3, 5], 3), 1)

    def test_project(self):
        registry = ProjectRegistry(self.storage)
        project = registry.create("ATLAS")
        self.assertEqual(registry.get(project.project_id).name, "ATLAS")

    def test_lab(self):
        registry = LabRegistry()
        session = registry.start("student1", "Computer Science")
        self.assertEqual(session.status, "active")

    def test_continuity(self):
        engine = ContinuityEngine(self.storage)
        engine.checkpoint("P1", {"progress": 50})
        self.assertTrue(engine.audit("P1")["valid"])

    def test_computing(self):
        self.assertAlmostEqual(calculate_gc_content("GGCCAT"), 66.6667, places=3)

    def test_security(self):
        access = AccessController()
        self.assertTrue(access.authorize("administrator", "admin"))
        self.assertFalse(access.authorize("student", "admin"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
