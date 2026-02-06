import re

import passwordEntry
class passService:
    def __init__(self):
        self.service=self.Service()
        self.entries = self.service.load()

    def add(self, app , name , password):
        entry = passwordEntry(self, app , name , password)
        self.entries.append(entry)
        self.service.save(self.entries)
        return entry
    def view_entries(self):
        return self.entries

    def search(self,app, name ,password,keyword):
        keyword = keyword.lower()
        results = []
        for entry in self.entries:
            if keyword.lower() in entry.name:
                results.append(entry)
        return results
    def delete(self , app_name):
        self.service.delete(app_name)
        app_name = app_name.lower()

        deleted= False

        for entry in self.entries:
            if entry.name.lower() == app_name.lower():
                deleted = True
                continue





