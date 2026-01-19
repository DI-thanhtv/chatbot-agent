from enum import Enum


class RequestType(int, Enum):
    rest = 0
    go_late = 1
    leave_early = 2


class WorkStatus(str, Enum):
    working = "WORKING"
    rest = "REST"
    retirement = "RETIREMENT"
    leave_of_absence = "LEAVE_OF_ABSENCE"


class SalaryComponentType(str, Enum):
    allowance = "ALLOWANCE"
    deduction = "DEDUCTION"

class RoleMessage(str, Enum):
    llm = "LLM"
    user = "USER"
