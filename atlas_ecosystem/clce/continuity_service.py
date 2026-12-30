
"""Unified service composition for CLCE."""

from .continuity_engine import ContinuityEngine
from .storage_backend import StorageBackend
from .access_control import AccessController
from .version_control import ProjectVersionControl
from .recovery_manager import RecoveryManager
from .collaboration_engine import CollaborationEngine
from .dependency_graph import DependencyGraph
from .project_lock import ProjectLockManager
from .approval_manager import ApprovalManager
from .activity_history import ActivityHistory
from .notification_manager import NotificationManager
from .capability_matcher import CapabilityMatcher
from .continuity_auditor import ContinuityAuditor
from .transfer_manager import TransferManager


class CLCEService:
    def __init__(self, storage_root: str = "atlas_data/clce"):
        self.engine = ContinuityEngine()
        self.storage = StorageBackend(storage_root)
        self.access = AccessController()
        self.versions = ProjectVersionControl()
        self.recovery = RecoveryManager(
            self.storage,
            self.versions,
        )
        self.collaboration = CollaborationEngine()
        self.dependencies = DependencyGraph()
        self.locks = ProjectLockManager()
        self.approvals = ApprovalManager()
        self.activity = ActivityHistory()
        self.notifications = NotificationManager()
        self.matcher = CapabilityMatcher(self.engine.laboratories)

        self.transfer_manager = TransferManager(
            self.engine.projects,
            self.engine.transfers,
            self.engine.states,
            self.engine.provenance,
            self.approvals,
        )

        self.auditor = ContinuityAuditor(
            self.engine.projects,
            self.engine.states,
            self.engine.provenance,
        )

    def health(self) -> dict:
        return {
            "service": "CLCE",
            "status": "initialized",
            "registered_projects": len(
                self.engine.projects.list_projects()
            ),
            "registered_laboratories": len(
                self.engine.laboratories.list_laboratories()
            ),
        }
