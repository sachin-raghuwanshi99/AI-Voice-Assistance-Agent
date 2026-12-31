import enum
import logging

from livekit.agents import Agent, function_tool

logger = logging.getLogger("temperature-control")
logger.setLevel(logging.INFO)


class Zone(enum.Enum):
    LIVING_ROOM = "living_room"
    BEDROOM = "bedroom"
    KITCHEN = "kitchen"
    BATHROOM = "bathroom"
    OFFICE = "office"


class AssistantFnc(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions=(
                "You are a voice assistant created by LiveKit. Your interface with users will be voice. "
                "Use short and concise responses, and avoid unpronounceable punctuation."
            )
        )
        self._temperature = {
            Zone.LIVING_ROOM: 22,
            Zone.BEDROOM: 20,
            Zone.KITCHEN: 24,
            Zone.BATHROOM: 23,
            Zone.OFFICE: 21,
        }

    @function_tool()
    async def get_temperature(self, zone: Zone):
        """Get the temperature in a specific room.

        Args:
            zone: The specific zone
        """
        logger.info("get temp - zone %s", zone)
        temp = self._temperature[Zone(zone)]
        return f"The temperature in the {Zone(zone).value} is {temp}C"

    @function_tool()
    async def set_temperature(self, zone: Zone, temp: int):
        """Set the temperature in a specific room.

        Args:
            zone: The specific zone
            temp: The temperature to set
        """
        logger.info("set temp - zone %s, temp: %s", zone, temp)
        self._temperature[Zone(zone)] = temp
        return f"The temperature in the {Zone(zone).value} is now {temp}C"