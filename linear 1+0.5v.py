def update_discrete(dt=1):   # dt in seconds
    global step

    # rainfall
    for r in all_squares:
        for s in r:
            s.water_currently_present+=s.rainfall/60.0

    v0=0
    for r in all_squares:
        for s in r:
            v0+=s.water_currently_present

    # drain rate
    drain=(1+0.5*v0)*(dt/60.0)

    drain=min(drain,v0)

    # distribute drain proportionally
    if v0>0:
        for r in all_squares:
            for s in r:
                frac=s.water_currently_present/v0
                s.water_currently_present-=drain*frac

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
