import math

class my_square:
    def __init__(self, r, c, d):
        self.row = r
        self.column = c
        self.descriptor = d.lower()

        self.rainfall = 0.0
        self.capacity = 0.0
        self.drainrate = 0.0
        self.transfer_rate = 0.0
        self.water_currently_present = 0.0

        match self.descriptor:
            case 'lowland':
                self.capacity = 100.0
                self.drainrate = 5.0
                self.transfer_rate = 1.0
            case 'mountain':
                self.rainfall = 15.0
                self.capacity = 20.0
                self.drainrate = 10.0
                self.transfer_rate = 2.0
            case 'ocean':
                self.capacity = math.inf
            case _:
                raise ValueError('Invalid descriptor')


all_squares = [
    [my_square(1,1,'lowland'), my_square(1,2,'lowland'), my_square(1,3,'lowland')],
    [my_square(2,1,'lowland'), my_square(2,2,'mountain'), my_square(2,3,'lowland')],
    [my_square(3,1,'lowland'), my_square(3,2,'lowland'), my_square(3,3,'ocean')]
]


def display_water():
    print()
    for r in all_squares:
        for s in r:
            print(f"{s.water_currently_present:.2f}", end="  ")
        print()


# Precompute neighbours (EFFICIENCY BOOST)
adj = {}
for r in all_squares:
    for s in r:
        n = []
        for rr in all_squares:
            for t in rr:
                if abs(s.row - t.row) + abs(s.column - t.column) == 1:
                    n.append(t)
        adj[s] = n


def update():
    # rainfall
    for r in all_squares:
        for s in r:
            s.water_currently_present += s.rainfall / 60.0

    # drainage
    for r in all_squares:
        for s in r:
            s.water_currently_present -= min(
                s.drainrate / 60.0,
                s.water_currently_present
            )

    # transfer
    for r in all_squares:
        for s in r:
            if s.water_currently_present > s.capacity:
                w = min(s.transfer_rate, s.water_currently_present)
                s.water_currently_present -= w

                if adj[s]:
                    share = w / 4
                    for t in adj[s]:
                        t.water_currently_present += share
def run(a):
    for i in range(a):
        update()
run(1000)
display_water()
