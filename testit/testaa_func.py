from inspect import get_annotations
from typing import get_type_hints
import pytest

from pydantic import ValidationError
from pydantic_expost import validate_call_expost


@validate_call_expost
def _sum_imm(a: int, b: int) -> int:
  return f'*{a+b}*'

@validate_call_expost(validate_return=True)
def _sum_arg(a: int, b: int) -> int:
  return f'*{a+b}*'

@validate_call_expost(validate_return=True)
def _sum_arg_int(a: int, b: int) -> int:
  return a + b


class Testi:

  def testaa_imm(self):
    assert _sum_imm(1, 2) == '*3*'
    with pytest.raises(ValidationError):
      _sum_imm('a', 'b')
    # def testaa_imm

  def testaa_arg(self):
    assert _sum_arg_int(1, 2) == 3
    with pytest.raises(ValidationError):
      _sum_arg(1, 2)
    with pytest.raises(ValidationError):
      _sum_arg('a', 'b')
    # def testaa_expost_arg

  def testaa_annotate(self):
    assert get_annotations(_sum_imm), {
      'a': int,
      'b': int,
      '__return__': int,
    }
    assert get_type_hints(_sum_imm), {
      'a': int,
      'b': int,
      '__return__': int,
    }
    # def testaa_annotate

  # class Testi
