import datetime
from typing import TypedDict
import datetime


class ContainerInfo(TypedDict):
  id: str
  host_url: str
  created_at: datetime

class RunCommandResult(TypedDict):
    std_out: str
    std_err: str
    exit_code: int
    success: bool

class ContainerInfo(TypedDict):
    id: str
    host_url: str
    created_at: datetime