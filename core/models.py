# core/models.py


from dataclasses import dataclass


@dataclass(frozen=True)
class Task:
    id: int
    mi: int

    def __post_init__(self):
        if self.mi <= 0:
            raise ValueError("Task MI must be positive.")


@dataclass(frozen=True)
class VirtualMachine:
    id: int
    mips: int

    def __post_init__(self):
        if self.mips <= 0:
            raise ValueError("VM MIPS must be positive.")
