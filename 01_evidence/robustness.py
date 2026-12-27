"""How stable is the bottleneck ranking if my 1-5 scores are wrong by one point? Seeded."""
import random
import data as d

def run(trials=20000, seed=7):
    rng, hits = random.Random(seed), {x[0]: 0 for x in d.FAILURES}
    for _ in range(trials):
        sc = []
        for x in d.FAILURES:
            s, l, dt = (min(5, max(1, v + rng.choice((-1, 0, 1)))) for v in x[4:7])
            sc.append((s * l * dt, rng.random(), x[0]))  # random tie-break
        for _, _, k in sorted(sc, reverse=True)[:5]:
            hits[k] += 1
    return {k: v / trials for k, v in hits.items()}

if __name__ == "__main__":
    share = run()
    for x in sorted(d.FAILURES, key=lambda x: -share[x[0]]):
        print(f"{x[0]} top5={share[x[0]]:.0%} rpn={x[4]*x[5]*x[6]:>2} sxl={x[4]*x[5]:>2}  {x[2]}")
