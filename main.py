#!/usr/bin/env python3
import argparse
import json
import math

from attention_warrior.core import *


def print_attention(*, table=False):
    head = AttentionHead(3)
    query = [1, 0, 1]
    keys = [[1, 0, 0], [0, 1, 0], [1, 0, 1]]
    values = [[1, 0], [0, 1], [1, 1]]
    result = head.attend(query, keys, values)
    if not table:
        print(result)
        return

    output, weights = result
    print("key    score    weight")
    for index, (key, weight) in enumerate(zip(keys, weights)):
        score = dot(query, key) / math.sqrt(head.dim)
        print(f"{index:>3}  {score:>7.3f}  {weight:>8.6f}")
    print("out  [" + ", ".join(f"{value:.6f}" for value in output) + "]")


def main():
    print(PROJECT + " :: " + DOMAIN)
    rows=run_scenarios(8)
    for row in rows:
        print("{name} energy={energy:.5f} peak={peak:.5f}".format(**row))
    if DOMAIN == "montecarlo":
        path, trace, rate = metropolis_paths(steps=80)
        print("acceptance", round(rate,3)); print(trace.render(4))
    elif DOMAIN == "entropy":
        print(json.dumps(compression_report("rune rage winter code"), sort_keys=True))
    elif DOMAIN == "neural":
        net=TinyNetwork(); data=battle_dataset(20)
        for _ in range(4):
            for x,y in data: net.train_one(x,y)
        print("prediction", round(net.forward(data[0][0])[1],3))
    elif DOMAIN == "quantum":
        c=Circuit().add("H",H).add("X",X).add("H",H)
        print(c.ascii()); print([round(abs(x)**2,3) for x in c.run()])
    elif DOMAIN == "rl":
        q,trace=q_learn(episodes=8); print(trace.render(4))
    elif DOMAIN == "attention":
        print_attention()
    elif DOMAIN == "resilience":
        cb=CircuitBreaker(); [cb.record(False) for _ in range(3)]; print(cb.status())
    else:
        print(simulate(12).render(4))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the Attention Warrior demo.")
    parser.add_argument("--attend", action="store_true", help="Show only the attention scores, weights and output.")
    if parser.parse_args().attend:
        print_attention(table=True)
    else:
        main()
