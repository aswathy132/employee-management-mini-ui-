from developer import Developer

class Manager(Developer):
    def __init__(self,employee_id,name,email,programming_language,team_size):
        super().__init__(employee_id,name,email)
        self.team_size = team.size
    
    def display_details(self):
        details =super().display_details()
        details["team_size"] =self.team_size
        return details