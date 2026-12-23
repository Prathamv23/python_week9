# class Agent:

#     def __init__(self, name: str, agent_id: int):
#         self.name = name
#         self.agent_id = agent_id


# class Ticket:

#     def __init__(self, subject: str, assigned_agent: Agent):
#         self.subject = subject
#         self.assigned_agent = assigned_agent


# agent1 = Agent("Amit", 101)

# ticket1 = Ticket("Login issue", agent1)

# print(ticket1.subject)
# print(ticket1.assigned_agent.name)

class Agent:
    def __init__(self, name: str, agent_id: int):
        self.name = name
        self.agent_id = agent_id

class Ticket:
    def __init__(self, subject: str, assigned_agent : Agent):
        self.subject = subject
        self.assigned_agent = assigned_agent

my_agent = Agent("Pratham",101)

my_ticket = Ticket("Login issues",my_agent)

print(my_ticket.assigned_agent.name)
print(my_ticket.subject)
        
        



