import carb
import numpy as np
import omni
import omni.appwindow  # Contains handle to keyboard

from .base_ui import BaseSample
from leatherback.example.ackermann.leatherback import LeatherbackPolicy

import os
from isaacsim.core.api.objects import VisualSphere

class LeatherbackExample(BaseSample):
    def __init__(self) -> None:
        super().__init__()
        self._world_settings["stage_units_in_meters"] = 1.0
        self._world_settings["physics_dt"] = 1 / 60 # 1.0 / 500.0 # change
        self._world_settings["rendering_dt"] = 1 / 50 # 10.0 / 500.0 # change
        self._base_command = [0.0, 0.0, 0.0]
        self.base_command = [0.0, 0.0, 0.0]

        # Modify this to get commands as waypoints
        # bindings for keyboard to command
        self._input_keyboard_mapping = {
            # forward command
            "NUMPAD_8": [2.0, 0.0, 0.0],
            "UP": [2.0, 0.0, 0.0],
            # back command
            "NUMPAD_2": [-2.0, 0.0, 0.0],
            "DOWN": [-2.0, 0.0, 0.0],
            # left command
            "NUMPAD_6": [0.0, -2.0, 0.0],
            "RIGHT": [0.0, -2.0, 0.0],
            # right command
            "NUMPAD_4": [0.0, 2.0, 0.0],
            "LEFT": [0.0, 2.0, 0.0],
            # yaw command (positive)
            "NUMPAD_7": [0.0, 0.0, 2.0],
            "N": [0.0, 0.0, 2.0],
            # yaw command (negative)
            "NUMPAD_9": [0.0, 0.0, -2.0],
            "M": [0.0, 0.0, -2.0],
        }

    def setup_scene(self) -> None:
        self._world.scene.add_default_ground_plane(
            z_position=0,
            name="default_ground_plane",
            prim_path="/World/defaultGroundPlane",
            static_friction=0.2,
            dynamic_friction=0.2,
            restitution=0.01,
        )
        script_dir = os.path.dirname(__file__)
        # The ui-component-library has no function so it only gets the stringfield on change: so its set to "/home/"
        if self._relative_path == "/home/":
            relative_path = os.path.join("../../../../", "assets")
            full_path = os.path.abspath(os.path.join(script_dir, relative_path))
            usd_path = os.path.abspath(os.path.join(full_path, "leatherback_simple_better.usd"))
        else:
            relative_path = self._relative_path
            full_path = os.path.abspath(os.path.join(script_dir, relative_path))
            usd_path = os.path.abspath(os.path.join(full_path, "leatherback_simple_better.usd"))
        # setup the robot
        self.leatherback = LeatherbackPolicy(
            prim_path="/World/leatherback", 
            name="leatherback", 
            policy_path = full_path, 
            usd_path = usd_path, 
            position=np.array([-1, 0, 0.05]), 
            )

        timeline = omni.timeline.get_timeline_interface()
        self._event_timer_callback = timeline.get_timeline_event_stream().create_subscription_to_pop_by_type(
            int(omni.timeline.TimelineEventType.STOP), self._timeline_timer_callback_fn
        )
    # region Command input
    # change this to take the mouse stuff
    async def setup_post_load(self) -> None:
        self._appwindow = omni.appwindow.get_default_app_window()
        self._input = carb.input.acquire_input_interface() 
        self._keyboard = self._appwindow.get_keyboard()
        self.mouse = self._appwindow.get_mouse()

        self._sub_keyboard = self._input.subscribe_to_keyboard_events(self._keyboard, self._sub_keyboard_event)
        self._sub_mouse = self._input.subscribe_to_mouse_events(self.mouse, self._sub_mouse_event)
        # there is no subscribe_to_mouse_events
        # carb.input.MouseEventType.MIDDLE_BUTTON_DOWN
        # self.val = self._input.get_mouse_value(self.mouse, carb.input.MouseInput.MIDDLE_BUTTON)
        # self.val = self._input.get_mouse_value(self.mouse, carb.input.MouseEventType.MIDDLE_BUTTON_DOWN)
        # if self.val: print(f"MIDDLE_BUTTON : {self.val}")
        

        self._physics_ready = False
        self.get_world().add_physics_callback("physics_step", callback_fn=self.on_physics_step)
        await self.get_world().play_async()

    async def setup_post_reset(self) -> None:
        self._physics_ready = False
        await self._world.play_async()

    def on_physics_step(self, step_size) -> None:
        if self._physics_ready:
            self.leatherback.forward(step_size, self._base_command)
            VisualSphere(
                prim_path="/new_cube_2",
                name="cube_1",
                position=self._base_command,
                # scale=np.array([0.6, 0.5, 0.2]),
                # size=1.0,
                radius = 0.1,
                color=np.array([255, 0, 0]),
                )
        else:
            self._physics_ready = True
            self.leatherback.robot.initialize()
            self.leatherback.robot.post_reset()
    
    # region Command input
    # change this to mouse stuff
    def _sub_keyboard_event(self, event, *args, **kwargs) -> bool:
        """Subscriber callback to when kit is updated."""

        # when a key is pressed or released  the command is adjusted w.r.t the key-mapping
        if event.type == carb.input.KeyboardEventType.KEY_PRESS:
            # on pressing, the command is incremented
            if event.input.name in self._input_keyboard_mapping:
                self._base_command += np.array(self._input_keyboard_mapping[event.input.name])

        elif event.type == carb.input.KeyboardEventType.KEY_RELEASE:
            # on release, the command is decremented
            if event.input.name in self._input_keyboard_mapping:
                self._base_command -= np.array(self._input_keyboard_mapping[event.input.name])
        return True
    
    # region _sub_mouse_event
    def _sub_mouse_event(self, event: carb.input.MouseEvent, *args, **kwargs) -> bool:
        """Subscriber callback to when kit is updated."""

        # when a key is pressed or released  the command is adjusted w.r.t the key-mapping
        if event.type == carb.input.MouseEventType.MIDDLE_BUTTON_DOWN and event.button == carb.input.MouseButton.MIDDLE:
            # self._base_command += np.array(self._input_keyboard_mapping[event.input.name])
            (x,y) = self._input.get_mouse_coords_pixel(self.mouse)
            print(f"get_mouse_coords_pixel : {x,y}")
            val = self.input.get_mouse_value(self.mouse, carb.input.MouseInput.MIDDLE_BUTTON)
            if val: print(f"MIDDLE_BUTTON : {val}")
        
        # The waypoint must be updated on release otherwise it gonna send a constant stream
        elif event.type == carb.input.MouseEventType.MIDDLE_BUTTON_UP:
            (x,y) = self._input.get_mouse_coords_pixel(self.mouse)
            print(f"get_mouse_coords_pixel : {x,y}")
        #     # on release, the command is decremented
        #     if event.input.name in self._input_keyboard_mapping:
        #         self._base_command -= np.array(self._input_keyboard_mapping[event.input.name])
        return True

    def _timeline_timer_callback_fn(self, event) -> None:
        if self.leatherback:
            self._physics_ready = False

    def world_cleanup(self):
        self._event_timer_callback = None
        if self._world.physics_callback_exists("physics_step"):
            self._world.remove_physics_callback("physics_step")
