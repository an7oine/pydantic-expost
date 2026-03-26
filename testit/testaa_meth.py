import pytest

from pydantic import ValidationError
from pydantic_expost import validate_call_expost


class Testi:

  @pytest.fixture
  def c(self):
    class c(int):
      @validate_call_expost
      def _sum_imm(a: int, b: int) -> int:
        return f'*{a+b}*'

      @validate_call_expost(validate_return=True)
      def _sum_arg(a: int, b: int) -> int:
        return f'*{a+b}*'

      @validate_call_expost(validate_return=True)
      def _sum_arg_int(a: int, b: int) -> int:
        return a + b
    return c
    # def c

  def testaa_imm(self, c):
    assert c._sum_imm(1, 2) == '*3*'
    with pytest.raises(ValidationError):
      c._sum_imm('a', 'b')
    # def testaa_imm

  def testaa_arg(self, c):
    assert c._sum_arg_int(1, 2) == 3
    with pytest.raises(ValidationError):
      c._sum_arg(1, 2)
    with pytest.raises(ValidationError):
      c._sum_arg('a', 'b')
    # def testaa_arg

  # class Testi
