from __future__ import annotations

import math
def solve(stats,values):
    scores={}
    for label,features in stats.items():
        score=math.log(features[0])
        for x,(mu,var) in zip(values,features[1]):
            if var<=0: raise ValueError("variance must be positive")
            score+=-0.5*math.log(2*math.pi*var)-(x-mu)**2/(2*var)
        scores[label]=score
    return max(scores,key=scores.get)
