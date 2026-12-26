
from engine.core.game_object import GameObject
from engine.core.component import Component


class TestComponent(Component):

    def update(self, delta_time):
        print("Component updated:", delta_time)


obj = GameObject("TestObject")

component = TestComponent()

obj.add_component(component)

print("Name:", obj.name)
print("Transform:", obj.transform)
print("Component attached:", obj.get_component(TestComponent) is component)

obj.update(0.016)

obj.remove_component(component)

print("Component removed:", component.game_object is None)
