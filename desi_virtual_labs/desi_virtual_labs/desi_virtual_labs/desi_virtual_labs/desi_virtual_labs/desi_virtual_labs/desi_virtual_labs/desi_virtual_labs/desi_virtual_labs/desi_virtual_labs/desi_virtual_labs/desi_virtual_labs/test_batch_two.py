
"""
DESI∞ BATCH TWO VALIDATION TESTER
Tests all ten scientific simulation modules.
"""

import unittest

from physics_simulation_engine import PhysicsSimulationEngine
from chemistry_simulation_engine import ChemistrySimulationEngine
from biology_simulation_engine import BiologySimulationEngine
from electronics_simulation_engine import ElectronicsSimulationEngine
from robotics_simulation_engine import RoboticsSimulationEngine
from mechanical_simulation_engine import MechanicalSimulationEngine
from materials_simulation_engine import MaterialsSimulationEngine
from fluid_dynamics_simulation_engine import FluidDynamicsSimulationEngine
from instrumentation_simulation_engine import InstrumentationSimulationEngine
from external_simulation_integrations import IntegrationManager


class TestDESIInfinityBatchTwo(unittest.TestCase):

    def test_physics(self):
        engine = PhysicsSimulationEngine()
        result = engine.calculate_force(10, 5)
        self.assertEqual(result.values["force"], 50)

    def test_chemistry(self):
        engine = ChemistrySimulationEngine()
        result = engine.calculate_moles(18, 18)
        self.assertEqual(result.values["moles"], 1)

    def test_biology(self):
        engine = BiologySimulationEngine()
        result = engine.calculate_magnification(40, 2)
        self.assertEqual(result.values["magnification"], 20)

    def test_electronics(self):
        engine = ElectronicsSimulationEngine()
        result = engine.ohms_law(voltage=12, resistance=4)
        self.assertEqual(result.values["current"], 3)

    def test_robotics(self):
        engine = RoboticsSimulationEngine()
        result = engine.calculate_robot_speed(100, 10)
        self.assertEqual(result.values["speed"], 10)

    def test_mechanical(self):
        engine = MechanicalSimulationEngine()
        result = engine.calculate_torque(20, 0.5)
        self.assertAlmostEqual(result.values["torque"], 10)

    def test_materials(self):
        engine = MaterialsSimulationEngine()
        result = engine.calculate_density(10, 0.002)
        self.assertAlmostEqual(result.values["density"], 5000)

    def test_fluid_dynamics(self):
        engine = FluidDynamicsSimulationEngine()
        result = engine.hydrostatic_pressure(1000, 5)
        self.assertAlmostEqual(result.values["pressure"], 49050)

    def test_instrumentation(self):
        engine = InstrumentationSimulationEngine()
        result = engine.analyse_readings([20, 21, 19, 22, 20])
        self.assertEqual(result.values["mean"], 20.4)

    def test_external_integration(self):
        manager = IntegrationManager()

        manager.connect_local_engine(
            "physics",
            PhysicsSimulationEngine()
        )

        result = manager.run_simulation(
            "physics",
            "calculate_force",
            {"mass": 10, "acceleration": 5}
        )

        self.assertEqual(result["values"]["force"], 50)

    def test_invalid_physics_input(self):
        engine = PhysicsSimulationEngine()

        with self.assertRaises(ValueError):
            engine.calculate_motion(10, 2, -5)

    def test_invalid_chemistry_input(self):
        engine = ChemistrySimulationEngine()

        with self.assertRaises(ValueError):
            engine.calculate_moles(10, 0)


if __name__ == "__main__":

    print("\nDESI∞ BATCH TWO VALIDATION")
    print("=" * 40)

    unittest.main(verbosity=2)
