from enum import Enum

class Marker(Enum):
    SMOKE = "smoke"
    REGRESSION = "regression"
    FLAKY = "flaky"
    SECURITY = "security"