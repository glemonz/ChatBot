class Qvalue:
    def __init__(self, state, action):
        self.state = state
        self.action = action
        self.score = 0
        self.feedback = 0
        self.reviewed = False

    @property
    def total_score(self):
        return self.score + self.feedback

    def reward(self, points):
        self.score += points

    def punish(self, points):
        self.score -= points

    def edit_reply(self, new_reply):
        if self.action != new_reply:
            self.score = 0
            self.feedback = 0
            self.reviewed = False
        self.action = new_reply