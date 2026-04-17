import jason

class Database:

    def insert(self, name, email, password):
        with open('users.json', 'r') as rf:
            users=jason.load(rf)
             
            if email in users:
                return 0
            else:
                users[email]=[name, password]

        with open('users.json', 'w') as wf:
            json.dump(users, wf)
            retun 1

        