import math

# total volume
def total_v():
    s=0
    for r in all_squares:
        for x in r:
            s+=x.water_currently_present
    return s

def v_exact(t,c):
    return c*math.exp(-0.5*t)-2

def update_integrated():
    global step

    # rainfall
    for r in all_squares:
        for s in r:
            s.water_currently_present+=s.rainfall/60.0

    v0=total_v()
    t=step/60
    t2=(step+1)/60

    # find constant C from current v
    c=v0+2

    v1=v_exact(t2-t,c)

    dv=v1-v0   # change due to drainage

    # distribute drainage proportionally
    if v0>0:
        for r in all_squares:
            for s in r:
                frac=s.water_currently_present/v0
                s.water_currently_present+=dv*frac

    # overflow logic
    for r in all_squares:
        for s in r:
            if s.water_currently_present>s.capacity:
                w=min(s.transfer_rate,s.water_currently_present)
                s.water_currently_present-=w
                share=w/4
                for t in adj[s]:
                    t.water_currently_present+=share

    for r in all_squares:
        for s in r:
            if s.water_currently_present<0:
                s.water_currently_present=0

    step+=1
