import json
import math
import random
import time
import Connections as Con
import Parsers
from LanguageData import COMMANDS, FILLER, NOUNS, QUESTION_STARTERS, STARTER_SENTENCES, VERBS
from QValues import Qvalue


NEGATIONS = {
    "no", "not", "never", "none", "neither", "nobody", "nothing", "nowhere",
    "without", "cannot", "cant", "couldnt", "didnt", "doesnt", "dont",
    "hadnt", "hasnt", "havent", "isnt", "shouldnt", "wasnt", "werent",
    "wont", "wouldnt", "arent",
}


class Bot:
    def __init__(self, max_length=6):
        if max_length < 2:
            raise ValueError("max_length must be at least 2")

        self.words = []          # List of unique WordConnection objects
        self.bad_starters = {}   # {word: score} (> 0 means bad starter)
        self.bad_endings = {}    # {word: score} (> 0 means bad ending)
        self.qvalues = []        # List of Qvalue objects
        self.max_length = max_length
        self.starter_data_version = 0

        self.math_parser = Parsers.MathParser()
        self.dynamic_parser = Parsers.DynamicParser()

        # Stores the most recent turn so learn() can be called without arguments
        self.last_question = None
        self.last_response = None

        self.verbs = set(VERBS)
        self.nouns = set(NOUNS)
        self.filler = set(FILLER)
        self.question_starters = set(QUESTION_STARTERS)
        self.command_starters = set(COMMANDS)

    # ---------------------------------------------------------
    # Core Public API: get_response() & learn()
    # ---------------------------------------------------------
    def get_response(self, question, epsilon=0.4, learn_words=True):
        self.last_question = None
        self.last_response = None

        raw_q = question.lower().strip()
        if not raw_q:
            return ""

        # 1. Check MathParser before stripping math operators
        math_ans = self.math_parser.solve(raw_q)
        if math_ans is not None:
            return "the answer is " + math_ans

        # 2. Clean punctuation for text matching and learning
        clean_q = "".join(ch for ch in raw_q if ch.isalnum() or ch == " ")
        split_question = clean_q.split()
        if not split_question:
            return ""

        # 3. Check DynamicParser for live time, date, and day
        dynamic_ans = self.dynamic_parser.check(clean_q)
        if dynamic_ans is not None:
            return dynamic_ans

        # 4. Learn from the user's question
        if learn_words:
            self.learn_words(clean_q)

        # 5. Exploration vs. exploitation
        matching_qs = self.find_matching_qvalues(split_question)
        q_type = self.get_sentence_type(split_question)

        if random.random() < epsilon or not matching_qs:
            start_options = [
                c for c in self.words
                if c.first_word in split_question
                and self.bad_starters.get(c.first_word, 0) <= 0
            ]

            if not start_options:
                start_options = [
                    c for c in self.words
                    if c.first_word in split_question
                ]

            if not start_options:
                if not self.words:
                    response = random.choice(split_question)
                else:
                    good_starts = [
                        c for c in self.words
                        if self.bad_starters.get(c.first_word, 0) <= 0
                    ]
                    start_options = good_starts or self.words

            if start_options:
                if q_type == "question":
                    statement_starts = [
                        c for c in start_options
                        if c.first_word not in self.question_starters
                    ]
                    if statement_starts:
                        start_options = statement_starts

                current = random.choice(start_options)
                sentence = [current.first_word, current.second_word]

                for _ in range(self.max_length - 2):
                    if (
                        len(sentence) >= 3
                        and self.bad_endings.get(current.second_word, 0) <= 0
                    ):
                        break

                    next_options = [
                        c for c in self.words
                        if c.first_word == current.second_word
                    ]
                    if not next_options:
                        break

                    topic_options = [
                        c for c in next_options
                        if c.second_word in split_question
                        and c.second_word not in sentence
                    ]
                    current = random.choice(topic_options or next_options)
                    sentence.append(current.second_word)

                response = " ".join(sentence)
        else:
            response = max(matching_qs, key=lambda q: q.total_score).action

        # Save the turn so learn() knows what to score next
        self.last_question = clean_q
        self.last_response = response
        return response

    def learn(self, question=None, response=None, reward=None, alpha=0.4):
        q_text = question if question is not None else self.last_question
        r_text = response if response is not None else self.last_response

        # Skip if there is no text response to learn from
        if not q_text or not r_text:
            return None

        # Find an existing Qvalue for this state/action or create one
        target_q = None
        for q in self.qvalues:
            if q.state == q_text and q.action == r_text:
                target_q = q
                break

        if target_q is None:
            target_q = Qvalue(q_text, r_text)
            if reward is not None:
                target_q.score = alpha * self.score(r_text, q_text)
            self.qvalues.append(target_q)

        if reward is not None:
            target_q.feedback += reward
            target_q.reviewed = True
        else:
            points = self.score(r_text, q_text)
            delta = alpha * (points - target_q.score)
            if delta >= 0:
                target_q.reward(delta)
            else:
                target_q.punish(abs(delta))

        # Keep reviewed replies even when the automatic reply limit is reached.
        state_qs = [q for q in self.qvalues if q.state == target_q.state]
        unreviewed = [q for q in state_qs if not q.reviewed and q is not target_q]
        if len(state_qs) > 5 and unreviewed:
            worst_q = min(unreviewed, key=lambda q: q.total_score)
            self.qvalues.remove(worst_q)

        return target_q.total_score

    def self_train(self, sentences, rounds=15, epsilon=0.5):
        sentences = list(sentences)
        for s in sentences:
            clean_s = "".join(
                ch for ch in s.lower().strip()
                if ch.isalnum() or ch == " "
            )
            self.learn_words(clean_s)

        for _ in range(rounds):
            for q in sentences:
                self.get_response(q, epsilon, learn_words=False)
                self.learn()

    def learn_starters(self):
        if self.starter_data_version < 1:
            for sentence in STARTER_SENTENCES:
                self.learn_words(sentence)
            self.starter_data_version = 1

    # ---------------------------------------------------------
    # Vocabulary, Grammar & Scoring Helpers
    # ---------------------------------------------------------
    def learn_words(self, sentence):
        split_sentence = sentence.split()
        if not split_sentence:
            return

        for i in range(len(split_sentence) - 1):
            self.add_connection(split_sentence[i], split_sentence[i + 1])

        first = split_sentence[0]
        self.bad_starters[first] = self.bad_starters.get(first, 0) - 1
        for w in split_sentence[1:]:
            self.bad_starters[w] = self.bad_starters.get(w, 0) + 1

        for w in split_sentence[:-1]:
            self.bad_endings[w] = self.bad_endings.get(w, 0) + 1
        last = split_sentence[-1]
        self.bad_endings[last] = self.bad_endings.get(last, 0) - 1

    def add_connection(self, first, second):
        for c in self.words:
            if c.first_word == first and c.second_word == second:
                return
        self.words.append(Con.WordConnection(first, second))

    def get_sentence_type(self, split_words):
        if not split_words:
            return "statement"

        first = split_words[0]
        if first in self.question_starters:
            return "question"
        if first in self.command_starters:
            return "command"
        return "statement"

    def find_matching_qvalues(self, split_question, threshold=0.5):
        q_set = set(split_question)
        matches = []
        exact_matches = []
        question_negated = bool(q_set & NEGATIONS)

        for q in self.qvalues:
            state_words = q.state.split()
            if state_words == split_question:
                exact_matches.append(q)
                continue
            s_set = set(state_words)
            if bool(s_set & NEGATIONS) != question_negated:
                continue
            union = len(q_set | s_set)
            sim = len(q_set & s_set) / union if union else 0.0
            if sim >= threshold:
                matches.append(q)

        return exact_matches or matches

    def reward(self, response, reward):
        if not self.last_question:
            raise ValueError("Ask a text question before rewarding a response")
        if not isinstance(response, str) or not response.strip():
            raise ValueError("response must be a non-empty string")

        return self.learn(response=response, reward=reward)
    
    def score(self, response, question):
        score = 0
        split_response = response.split()
        split_question = question.split()
        if not split_response:
            return -20

        q_set = set(split_question)
        r_set = set(split_response)

        # 1. Filler-free keyword overlap
        q_keywords = q_set - self.filler
        r_keywords = r_set - self.filler
        shared_count = (
            len(q_keywords & r_keywords)
            if q_keywords else len(q_set & r_set)
        )

        if split_response == split_question:
            score -= 20
        elif shared_count == 0:
            score -= 6
        else:
            score += shared_count * 4
            score += min(len(q_keywords & r_keywords & self.nouns), 3)

        # 2. Sentence-type matching
        q_type = self.get_sentence_type(split_question)
        r_type = self.get_sentence_type(split_response)

        if q_type in ("question", "command"):
            if r_type == "statement":
                score += 8
            else:
                score -= 10
        elif q_type == "statement":
            if r_type in ("statement", "question"):
                score += 4

        # 3. Good starter, verb, and good ending
        if self.bad_starters.get(split_response[0], 0) > 0:
            score -= 10
        else:
            score += 4

        if any(w in self.verbs for w in split_response):
            score += 6
        else:
            score -= 10

        if self.bad_endings.get(split_response[-1], 0) > 0:
            score -= 10
        else:
            score += 4

        # 4. Conversational pronoun flip
        if ("you" in q_set or "your" in q_set) and (
            "i" in r_set or "my" in r_set
        ):
            score += 4

        # 5. Anti-loop penalty
        score -= 8 * (len(split_response) - len(r_set))

        # 6. Length and capped vocabulary bonus
        if len(split_response) < 3:
            score -= 10
        elif 3 <= len(split_response) <= 8:
            score += 4

        if shared_count > 0:
            known_words = (
                {c.first_word for c in self.words}
                | {c.second_word for c in self.words}
            )
            known_hits = sum(1 for w in split_response if w in known_words)
            score += min(known_hits, 5)

        return score

    # ---------------------------------------------------------
    # Persistence
    # ---------------------------------------------------------
    def export_memory(self):
        memory = {
            "format_version": 1,
            "starter_data_version": self.starter_data_version,
            "words": [
                {"first_word": c.first_word, "second_word": c.second_word}
                for c in self.words
            ],
            "bad_starters": self.bad_starters,
            "bad_endings": self.bad_endings,
            "qvalues": [
                {
                    "state": q.state,
                    "action": q.action,
                    "score": q.score,
                    "feedback": q.feedback,
                    "reviewed": q.reviewed,
                }
                for q in self.qvalues
            ],
        }
        return json.dumps(memory, indent=2, ensure_ascii=False, allow_nan=False)

    def import_memory(self, data):
        if not data:
            return

        if data.lstrip().startswith(("{", "[")):
            self._import_json_memory(data)
        else:
            self._import_legacy_memory(data)

    def _import_json_memory(self, data):
        memory = json.loads(data)
        if (
            not isinstance(memory, dict)
            or type(memory.get("format_version")) is not int
            or memory["format_version"] != 1
        ):
            raise ValueError("Unsupported or invalid JSON memory format")

        try:
            version = memory["starter_data_version"]
            connections = memory["words"]
            starters = memory["bad_starters"]
            endings = memory["bad_endings"]
            values = memory["qvalues"]

            if type(version) is not int or version < 0:
                raise ValueError("Invalid starter data version")
            if not isinstance(connections, list) or not isinstance(values, list):
                raise ValueError("Invalid word connections or Q-values")
            for scores in (starters, endings):
                if not isinstance(scores, dict) or any(
                    not isinstance(word, str) or type(score) is not int
                    for word, score in scores.items()
                ):
                    raise ValueError("Invalid starter or ending scores")

            words = []
            for connection in connections:
                first = connection["first_word"]
                second = connection["second_word"]
                if not isinstance(first, str) or not isinstance(second, str):
                    raise ValueError("Invalid word connection")
                words.append(Con.WordConnection(first, second))

            qvalues = []
            for value in values:
                state = value["state"]
                action = value["action"]
                score = value["score"]
                feedback = value["feedback"]
                reviewed = value["reviewed"]
                if (
                    not isinstance(state, str)
                    or not isinstance(action, str)
                    or type(score) not in (int, float)
                    or type(feedback) not in (int, float)
                    or not math.isfinite(score)
                    or not math.isfinite(feedback)
                    or type(reviewed) is not bool
                ):
                    raise ValueError("Invalid Q-value")
                q = Qvalue(state, action)
                q.score = score
                q.feedback = feedback
                q.reviewed = reviewed
                qvalues.append(q)
        except (KeyError, TypeError) as error:
            raise ValueError("Invalid JSON memory structure") from error

        self.words = words
        self.bad_starters = starters
        self.bad_endings = endings
        self.qvalues = qvalues
        self.starter_data_version = version

    def _import_legacy_memory(self, data):
        words = []
        starters = {}
        endings = {}
        qvalues = []
        version = 0

        for line in data.splitlines():
            if not line:
                continue
            parts = line.split("|")
            tag = parts[0]

            if tag == "V" and len(parts) == 2:
                version = int(parts[1])
            elif tag == "W" and len(parts) == 3:
                words.append(Con.WordConnection(parts[1], parts[2]))
            elif tag == "S" and len(parts) == 3:
                starters[parts[1]] = int(parts[2])
            elif tag == "E" and len(parts) == 3:
                endings[parts[1]] = int(parts[2])
            elif tag == "Q" and len(parts) in (4, 6):
                q = Qvalue(parts[1], parts[2])
                q.score = float(parts[3])
                if len(parts) == 6:
                    q.feedback = float(parts[4])
                    q.reviewed = bool(int(parts[5]))
                qvalues.append(q)
            else:
                raise ValueError("Invalid legacy memory record")

        self.words = words
        self.bad_starters = starters
        self.bad_endings = endings
        self.qvalues = qvalues
        self.starter_data_version = version

    def save(self, filename="bot_memory.json"):
        data = self.export_memory()

        try:
            import ti_system
        except ImportError:
            with open(filename, "w", encoding="utf-8") as f:
                f.write(data)
        else:
            ti_system.store_value("bot_mem", data)

    def load(self, filename="bot_memory.json"):
        try:
            import ti_system
        except ImportError:
            try:
                with open(filename, "r", encoding="utf-8") as f:
                    data = f.read()
            except FileNotFoundError:
                if filename != "bot_memory.json":
                    return False
                try:
                    with open("bot_memory.txt", "r", encoding="utf-8") as f:
                        data = f.read()
                except FileNotFoundError:
                    return False
            if not data.strip():
                raise ValueError("Memory file is empty")
        else:
            data = ti_system.recall_value("bot_mem")

        if not data:
            return False

        self.import_memory(data)
        return True
