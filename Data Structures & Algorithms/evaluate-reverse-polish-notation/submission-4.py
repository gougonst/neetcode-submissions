class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        s = []
        for token in tokens:
            if (
                token == '+'
                or token == '-'
                or token == '*'
                or token == '/'
            ):
                second = s.pop()
                first = s.pop()

                if token == '+':
                    s.append(first + second)
                elif token == '-':
                    s.append(first - second)
                elif token == '*':
                    s.append(first * second)
                elif token == '/':
                    s.append(int(first / second))
                else:
                    # Error handling
                    pass
            else:
                s.append(int(token))
        return s[-1]
                