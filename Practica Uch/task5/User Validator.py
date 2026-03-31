class UserValidator:

    def __init__(self, users):
        self.users = users

    def validate(self, user_id):

        if user_id not in self.users:
            raise Exception("User not found")

        if self.users[user_id]['banned']:
            raise Exception("User banned")