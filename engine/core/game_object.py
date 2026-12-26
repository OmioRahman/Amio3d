
from engine.core.transform import Transform


class GameObject:
    """
    Base object in an Amio3D scene.

    Every GameObject has:
    - A name
    - An enabled state
    - A Transform
    """

    def __init__(self, name="GameObject"):

        self.name = name
        self.enabled = True

        self.transform = Transform()

        self.components = []

    # --------------------------------------------------
    # COMPONENT MANAGEMENT
    # --------------------------------------------------

    def add_component(self, component):

        if component in self.components:
            return component

        component.game_object = self
        self.components.append(component)

        return component

    def get_component(self, component_type):

        for component in self.components:

            if isinstance(component, component_type):
                return component

        return None

    def remove_component(self, component):

        if component not in self.components:
            return False

        component.game_object = None
        self.components.remove(component)

        return True

    # --------------------------------------------------
    # OBJECT STATE
    # --------------------------------------------------

    def set_enabled(self, enabled):

        self.enabled = bool(enabled)

    def update(self, delta_time):

        if not self.enabled:
            return

        for component in self.components:

            if getattr(component, "enabled", True):
                component.update(delta_time)
