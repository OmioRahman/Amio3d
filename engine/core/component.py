
class Component:
    """
    Base class for all Amio3D components.

    Components can be attached to GameObjects
    to add functionality.
    """

    def __init__(self):

        self.game_object = None
        self.enabled = True

    def update(self, delta_time):
        """
        Called every frame by the owning GameObject.

        Override this method in custom components.
        """
        pass
