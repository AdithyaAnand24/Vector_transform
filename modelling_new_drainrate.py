import math

class my_square:
    def __init__(self,r,c,d):
        self.row=r
        self.column=c
        self.descriptor=d.lower()
        self.rainfall=0.0
        self.capacity=0.0
        self.transfer_rate=0.0
        self.water_currently_present=0.0

        match self.descriptor:
            case 'lowland':
                self.capacity=100.0
                self.transfer_rate=1.0
            case 'mountain':
                self.rainfall=15.0
                self.capacity=20.0
                self.transfer_rate=2.0
            case 'ocean':
                self.capacity=math.inf
            case _:
                raise ValueError('Invalid descriptor')

# grid
all_squares=[
    [my_square(1,1,'lowland'),my_square(1,2,'lowland'),my_square(1,3,'lowland')],
    [my_square(2,1,'lowland'),my_square(2,2,'mountain'),my_square(2,3,'lowland')],
    [my_square(3,1,'lowland'),my_square(3,2,'lowland'),my_square(3,3,'ocean')]
]

# display
def display_water():
    print()
    for r in all_squares:
        for s in r:
            print(f"{s.water_currently_present:.2f}",end="  ")
        print()

# adjacency
adj={}
for r in all_squares:
    for s in r:
        n=[]
        for rr in all_squares:
            for t in rr:
                if abs(s.row-t.row)+abs(s.column-t.column)==1:
                    n.append(t)
        adj[s]=n

step=0

def update():
    global step

    # --- Phase 1: rainfall ---
    for r in all_squares:
        for s in r:
            s.water_currently_present+=s.rainfall/60.0

    # --- Phase 2: drainage (exponential per square) ---
    t_hours=step/60
    for r in all_squares:
        for s in r:
            change=(s.water_currently_present+2)*(pow(0.5,t_hours))-2
            s.water_currently_present+=change

            if s.water_currently_present<0:
                s.water_currently_present=0

    # --- Phase 3: transfer (directional + non-cascading) ---
    delta={}
    for r in all_squares:
        for s in r:
            delta[s]=0

    for r in all_squares:
        for s in r:

            if s.water_currently_present<=s.capacity:
                continue

            neighbours=adj[s]

            valid=[]
            for i in neighbours:

                if s.descriptor=='ocean':
                    continue

                if s.descriptor=='lowland' and i.descriptor=='mountain':
                    continue

                valid.append(i)

            if not valid:
                continue

            w=min(s.transfer_rate,s.water_currently_present)
            share=w/len(valid)

            for i in valid:
                delta[i]+=share
                delta[s]-=share

    # apply transfers
    for s in delta:
        s.water_currently_present+=delta[s]

    # --- Phase 4: cleanup ---
    for r in all_squares:
        for s in r:
            if s.water_currently_present<0:
                s.water_currently_present=0

    step+=1

def run(a):
    for i in range(a):
        update()

run(600)
display_water()