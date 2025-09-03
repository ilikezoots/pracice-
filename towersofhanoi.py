class Towers:
    def __init__(self, origin):
        self.towers = [[0] * 3 for _ in range(3)]
        self.origin = origin
        self.tops = [3, 0, 0]
        self.fill()
    def fill(self):
        for i in range(3):
            self.towers[0][i] = 3 - i 
    def move(self, move_from, move_to):
        if self.tops[move_from] > 0 and (self.tops[move_to] == 0 or self.towers[move_from][self.tops[move_from] - 1] < self.towers[move_to][self.tops[move_to] - 1]):
            temp = self.towers[move_from][self.tops[move_from] - 1]
            self.towers[move_from][self.tops[move_from] - 1] = 0
            self.tops[move_from] -= 1
            self.towers[move_to][self.tops[move_to]] = temp
            self.tops[move_to] += 1
        else:
            print("Invalid move: Either the source tower is empty or the destination tower has a smaller disk on top.")
    def display(self):
        for i in range(3):
            print(f"Tower {i + 1}: {self.towers[i]}")
    def win(self):
        return self.towers[2] == [3, 2, 1]
x = 0         
tower1 = Towers(0)
tower1.display()
while not tower1.win() : 
    move_from = int(input("Enter where you want to pop from (1, 2, or 3): ")) - 1
    move_to = int(input("Enter where you want to push to (1, 2, or 3): ")) - 1
    tower1.move(move_from, move_to)
    tower1.display()
    x +=1 
print(f"hooray you won!!!!! you took {x} moves!")

