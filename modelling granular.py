import math

time_value=90000
time_unit='seconds'

unit_seconds={
    "hours":3600,
    "minutes":60,
    "seconds":1,
    "milliseconds":0.001,
    "nanoseconds":1e-9
}

if time_unit not in unit_seconds:
    raise ValueError("Invalid time unit")

dt=unit_seconds[time_unit]
total_seconds=time_value*unit_seconds[time_unit]
dt=1
steps=int(total_seconds/dt) 

sec_per_hour=3600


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


all_squares=[
    [my_square(1,1,'lowland'),my_square(1,2,'lowland'),my_square(1,3,'lowland')],
    [my_square(2,1,'lowland'),my_square(2,2,'mountain'),my_square(2,3,'lowland')],
    [my_square(3,1,'lowland'),my_square(3,2,'lowland'),my_square(3,3,'ocean')]
]


def display_water():
    print()
    for r in all_squares:
        for s in r:
            print(f"{s.water_currently_present:.2f}",end="  ")
        print()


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


def v(t):
    return t*t/8-2*t+100


def update():
    global step

    for r in all_squares:
        for s in r:
            s.water_currently_present+=s.rainfall*(dt/sec_per_hour)

    t=(step*dt)/sec_per_hour
    t2=((step+1)*dt)/sec_per_hour

    dv=v(t2)-v(t)

    for r in all_squares:
        for s in r:
            s.water_currently_present+=max(dv,-s.water_currently_present)

    for r in all_squares:
        for s in r:
            if s.water_currently_present>s.capacity:

                w=min(s.transfer_rate*(dt/60),s.water_currently_present)

                s.water_currently_present-=w

                share=w/4

                for t in adj[s]:
                    t.water_currently_present+=share

    for r in all_squares:
        for s in r:
            if s.water_currently_present<0:
                s.water_currently_present=0

    step+=1


def run(a):
    for i in range(a):
        update()


run(steps)
display_water()
