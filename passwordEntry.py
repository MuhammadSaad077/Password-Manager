import data

from passService import Password

class paswordEntry:
    def __init__(self,app,name,password):
        self.app = app
        self.name = name
        self.password = password

    def the_dic(self,app,name,password):
        return {
            "app":app,
            "name":name,
            "password":password
        }
    def from_dic(self,app,name,password):
        return paswordEntry(
            data["app"],
            data["name"],
            data["password"]
        )
def _str_(self,app,name,password):
    return f"{app},{name},{password}"