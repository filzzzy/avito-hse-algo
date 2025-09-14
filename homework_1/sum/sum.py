from typing import List
import math


def max_even_sum(numbers: List[int]) -> int:
    total_sum = sum(numbers)

    if total_sum % 2 == 0:
        return total_sum

    min_odd = math.inf
    for num in numbers:
        if num % 2 != 0 and num < min_odd:
            min_odd = num
    
    if min_odd is math.inf:
        return 0

    return total_sum - min_odd

def parse_input(input_string: str) -> List[int]:
    return [int(x) for x in input_string.split()]