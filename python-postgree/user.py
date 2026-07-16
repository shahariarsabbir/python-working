class User:
    def __init__(self,first_name,last_name,email,id):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.id = id

    def __repr__(self):
        return'<user {} {} {} {}>'.format(
            self.first_name,
            self.last_name,
            self.email,
            self.id)