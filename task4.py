def validate_brackets(code: str) -> bool:
    stack = []
    brackets_map = {
        ')': '(',
        ']': '[',
        '}': '{'
    }
    for char in code:
        if char in brackets_map.values():
            stack.append(char)
        elif char in brackets_map:
            if not stack or stack[-1] != brackets_map[char]:
                return False
            stack.pop()
    return len(stack) == 0
print(" Перевірка синтаксису (Баланс дужок) ")
code_correct = "if (x > 0) { list[0] = (a + b); }"
print(f"Код 1: {code_correct}")
print(f"Результат: {validate_brackets(code_correct)}")
code_wrong_order = "import { f } from 'module'; ( [ ) ]"
print(f"Код 2: {code_wrong_order}")
print(f"Результат: {validate_brackets(code_wrong_order)}")
code_no_pair = "function test() { print('hello';"
print(f"Код 3: {code_no_pair}")
print(f"Результат: {validate_brackets(code_no_pair)}") 

