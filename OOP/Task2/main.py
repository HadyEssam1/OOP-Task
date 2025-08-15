class VotingSystem:
    def __init__(self):
        # Private dictionary to store candidates and their votes
        self.__candidates = {}

    def add_candidate(self, name):
        if name in self.__candidates:
            print(f"Candidate '{name}' already exists!")
        else:
            self.__candidates[name] = 0
            print(f"Candidate '{name}' added successfully.")

    def remove_candidate(self, name):
        if name in self.__candidates:
            del self.__candidates[name]
            print(f"Candidate '{name}' removed successfully.")
        else:
            print(f"Candidate '{name}' not found.")

    def vote_to_candidate(self, name):
        if name in self.__candidates:
            self.__candidates[name] += 1
            print(f"Vote cast to '{name}'.")
        else:
            print(f"Candidate '{name}' not found.")

    def display_winner(self):
        if not self.__candidates:
            print("No candidates available.")
            return
        
        winner = max(self.__candidates, key=self.__candidates.get)
        votes = self.__candidates[winner]
        print(f"Winner: {winner} with {votes} votes.")

    def display_candidates(self):
        if not self.__candidates:
            print("No candidates available.")
            return
        print("Current Candidates and Votes:")
        for name, votes in self.__candidates.items():
            print(f"{name}: {votes} votes")


# Example Usage:
vs = VotingSystem()

vs.add_candidate("Alice")
vs.add_candidate("Bob")
vs.add_candidate("Charlie")

vs.vote_to_candidate("Alice")
vs.vote_to_candidate("Alice")
vs.vote_to_candidate("Bob")

vs.display_candidates()
vs.display_winner()
