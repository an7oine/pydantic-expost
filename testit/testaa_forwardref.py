from typing import Self
import pytest

from dataclasses import dataclass

from pydantic import validate_call, ValidationError
from pydantic_expost import validate_call_expost


@dataclass
class C:
  c: int

  with pytest.raises(Exception):
    @validate_call
    def __add__(self, d: 'D') -> Self:
      return C(self.c + d)

  @validate_call_expost
  def __add__(self, d: 'D') -> Self:
    return C(self.c + d)


class D(int):
  @classmethod
  def __get_pydantic_core_schema__(cls, source_type: int, *args, **kwargs):
    from pydantic_core import core_schema
    return core_schema.is_instance_schema(
      cls=source_type,
      serialization=core_schema.to_string_ser_schema(),
    )
    # def __get_pydantic_core_schema__


class Testi:

  def testi(self):
    assert C(1) + D(2) == C(3)
    with pytest.raises(ValidationError):
      C(1) + 2
    with pytest.raises(ValidationError):
      C(1) + None
    with pytest.raises(ValidationError):
      C(1) + '2'
    # def testi

  # class Testi
