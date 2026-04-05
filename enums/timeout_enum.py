from enum import Enum

class Timeout(Enum):
    SHORT = 5000
    DEFAULT = 15000
    LONG = 30000
    NETWORK_IDLE = 45000