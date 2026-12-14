from dataclasses import dataclass

@dataclass
class Artist:
    id : int
    name : str
    counter: int
    generi : set # uso un insieme per evitare i duplicati

    def __str__(self):
        return f"{self.id}, {self.name}"

    def __hash__(self):
        return hash(self.id)

    def __lt__(self, other):
        return self.id < other.id