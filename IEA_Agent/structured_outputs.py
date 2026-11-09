from typing import Union, List
from pydantic import BaseModel, Field


class Plan(BaseModel):
    """Plan to follow in future"""

    thought: str = Field(
          description="your thought here."
    )
    workflow: List[str] = Field(
          description="The task description: The step description."
    )
    output_message: str = Field(
          description="your output message here."
    )