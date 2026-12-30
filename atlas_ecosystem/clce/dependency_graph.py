
"""Project dependency graph with cycle prevention."""

from collections import defaultdict, deque
from threading import RLock


class DependencyGraph:
    def __init__(self):
        self._graph = defaultdict(set)
        self._lock = RLock()

    def _has_path(self, start: str, target: str) -> bool:
        queue = deque([start])
        visited = set()

        while queue:
            node = queue.popleft()
            if node == target:
                return True
            if node in visited:
                continue

            visited.add(node)
            queue.extend(self._graph.get(node, set()) - visited)

        return False

    def add_dependency(self, project_id: str, depends_on: str) -> None:
        if not project_id or not depends_on:
            raise ValueError("Both project IDs are required.")

        if project_id == depends_on:
            raise ValueError("A project cannot depend on itself.")

        with self._lock:
            if self._has_path(depends_on, project_id):
                raise ValueError("Dependency would create a cycle.")

            self._graph[project_id].add(depends_on)
            self._graph.setdefault(depends_on, set())

    def remove_dependency(self, project_id: str, depends_on: str) -> bool:
        with self._lock:
            dependencies = self._graph.get(project_id, set())
            if depends_on not in dependencies:
                return False
            dependencies.remove(depends_on)
            return True

    def dependencies(self, project_id: str) -> list[str]:
        with self._lock:
            return sorted(self._graph.get(project_id, set()))

    def all_dependencies(self, project_id: str) -> list[str]:
        with self._lock:
            result = set()
            queue = deque(self._graph.get(project_id, set()))

            while queue:
                node = queue.popleft()
                if node in result:
                    continue
                result.add(node)
                queue.extend(self._graph.get(node, set()))

            return sorted(result)
