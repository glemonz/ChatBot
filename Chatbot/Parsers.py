import math
import re
import time


class MathParser:
    def __init__(self):
        self.allowed_funcs = {
            "sqrt", "sin", "cos", "tan", "log", "abs", "max", "min"
        }

    def tokenize(self, text):
        tokens = []
        i = 0

        while i < len(text):
            ch = text[i]

            if ch.isdigit() or ch == ".":
                num = ""
                while i < len(text) and (text[i].isdigit() or text[i] == "."):
                    num += text[i]
                    i += 1
                tokens.append(float(num))
                continue

            elif ch.isalpha():
                word = ""
                while i < len(text) and text[i].isalpha():
                    word += text[i]
                    i += 1
                if word in self.allowed_funcs:
                    tokens.append(word)
                continue

            elif ch in "+-*/^(),":
                tokens.append(ch)

            i += 1

        return tokens

    def solve(self, text):
        text = text.lower().replace("what's", "what is").rstrip(" \t\r\n.?!")
        replacements = (
            (r"\bsquare\s+root(?:\s+of)?\b", "sqrt"),
            (r"\babsolute\s+value(?:\s+of)?\b", "abs"),
            (r"\bsine(?:\s+of)?\b", "sin"),
            (r"\bcosine(?:\s+of)?\b", "cos"),
            (r"\btangent(?:\s+of)?\b", "tan"),
            (r"\b(?:raised\s+to\s+)?the\s+power\s+of\b", "^"),
            (r"\bmultiplied\s+by\b", "*"),
            (r"\bdivided\s+by\b", "/"),
            (r"\bplus\b", "+"),
            (r"\bminus\b", "-"),
            (r"\btimes\b", "*"),
            (r"\bnegative\b", "-"),
        )
        natural_language = False
        for pattern, replacement in replacements:
            text, count = re.subn(pattern, replacement, text)
            natural_language = natural_language or count > 0

        if natural_language:
            allowed_words = self.allowed_funcs | {
                "a", "an", "and", "calculate", "can", "compute", "could",
                "evaluate", "find", "for", "how", "is", "me", "much", "of",
                "please", "result", "solve", "tell", "the", "to", "value",
                "what", "would", "you",
            }
            if any(word not in allowed_words for word in re.findall(r"[a-z]+", text)):
                return None

        try:
            tokens = self.tokenize(text)
        except ValueError:
            return None

        has_num = any(isinstance(t, float) for t in tokens)
        has_op = any(
            isinstance(t, str) and (t in "+-*/^" or t in self.allowed_funcs)
            for t in tokens
        )
        if not (has_num and has_op):
            return None

        pos = [0]

        def peek():
            return tokens[pos[0]] if pos[0] < len(tokens) else None

        def consume():
            tok = tokens[pos[0]]
            pos[0] += 1
            return tok

        def parse_expr():
            val = parse_term()
            while peek() in ("+", "-"):
                op = consume()
                right = parse_term()
                val = val + right if op == "+" else val - right
            return val

        def parse_term():
            val = parse_power()
            while peek() in ("*", "/"):
                op = consume()
                right = parse_power()

                if op == "*":
                    val *= right
                else:
                    if right == 0:
                        raise ZeroDivisionError
                    val /= right

            return val

        def parse_power():
            val = parse_factor()
            if peek() == "^":
                consume()
                val = val ** parse_power()
            return val

        def parse_factor():
            tok = peek()

            if tok == "-":
                consume()
                return -parse_factor()

            if tok == "(":
                consume()
                val = parse_expr()
                if peek() != ")":
                    raise ValueError("Missing closing parenthesis")
                consume()
                return val

            if isinstance(tok, float):
                consume()
                return tok

            if tok in self.allowed_funcs:
                func = consume()
                has_parenthesis = peek() == "("

                if has_parenthesis:
                    consume()

                if natural_language and not has_parenthesis and func not in ("max", "min"):
                    args = [parse_factor()]
                else:
                    args = [parse_expr()]
                while peek() == ",":
                    consume()
                    args.append(parse_expr())

                if has_parenthesis:
                    if peek() != ")":
                        raise ValueError("Missing closing parenthesis")
                    consume()

                return self._apply_func(func, args)

            raise ValueError("Invalid math")

        try:
            result = parse_expr()
            if pos[0] != len(tokens):
                return None
            if result == int(result):
                return str(int(result))
            return str(round(result, 6))
        except (ArithmeticError, TypeError, ValueError):
            return None

    def _apply_func(self, func, args):
        if func == "sqrt":
            return math.sqrt(args[0])
        elif func == "sin":
            return math.sin(args[0])
        elif func == "cos":
            return math.cos(args[0])
        elif func == "tan":
            return math.tan(args[0])
        elif func == "log":
            return math.log(args[0])
        elif func == "abs":
            return abs(args[0])
        elif func == "max":
            return max(args)
        elif func == "min":
            return min(args)

        raise ValueError("Unknown function")


class DynamicParser:
    def __init__(self, threshold=0.5):
        self.threshold = threshold

        # Map example questions to functions that generate live answers
        self.triggers = [
            ("what time is it", self.get_time),
            ("what is the current time", self.get_time),
            ("tell me the time", self.get_time),
            ("what is the date", self.get_date),
            ("what is todays date", self.get_date),
            ("what day is it", self.get_day),
            ("what day of the week is it", self.get_day),
        ]

    def get_time(self):
        t = time.localtime()
        hour = t[3]
        minute = t[4]
        ampm = "am" if hour < 12 else "pm"
        hour_12 = hour % 12 or 12
        min_str = "0" + str(minute) if minute < 10 else str(minute)
        return "the current time is " + str(hour_12) + ":" + min_str + " " + ampm

    def get_date(self):
        t = time.localtime()
        months = [
            "january", "february", "march", "april", "may", "june",
            "july", "august", "september", "october", "november", "december"
        ]
        return "today is " + months[t[1] - 1] + " " + str(t[2]) + " " + str(t[0])

    def get_day(self):
        t = time.localtime()
        days = [
            "monday", "tuesday", "wednesday", "thursday",
            "friday", "saturday", "sunday"
        ]
        return "today is " + days[t[6]]

    def check(self, clean_question):
        q_set = set(clean_question.split())
        if not q_set:
            return None

        best_func = None
        best_sim = 0.0

        for trigger_phrase, func in self.triggers:
            t_set = set(trigger_phrase.split())
            union = len(q_set | t_set)
            sim = len(q_set & t_set) / union if union else 0.0

            if sim > best_sim:
                best_sim = sim
                best_func = func

        if best_sim >= self.threshold and best_func is not None:
            return best_func()

        return None