class UserDomain:
    def __init__(self, id, name, email, celular, password_hash, status, is_admin=False):
        self.id = id
        self.name = name
        self.email = email
        self.celular = celular
        self.password_hash = password_hash
        self.status = status
        self.is_admin = is_admin

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "celular": self.celular,
            "status": self.status,
            "is_admin": self.is_admin
        }
    



