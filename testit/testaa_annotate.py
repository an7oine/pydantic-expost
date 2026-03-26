from inspect import get_annotations

from pydantic_expost import validate_call_expost


@validate_call_expost
def _sum(a: int, b: int) -> int:
  return a + b


class C(int):
  @validate_call_expost
  def _sum(self, b: int) -> int:
    return self + b


class Testi:

  def testi(self):
    assert get_annotations(_sum), {
      'a': int,
      'b': int,
      '__return__': int,
    }
    assert get_annotations(C._sum), {
      'b': int,
      '__return__': int,
    }
    # def testi

  # class Testi
