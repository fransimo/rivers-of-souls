import random

def build_labels():
    spec = [('a', 28), ('b', 32), ('c', 19), ('d', 14)]  # (prefix, count)
    return [f"{p}{i:02d}" for p, cnt in spec for i in range(1, cnt + 1)]

labels = build_labels()
random.shuffle(labels)

order_width = len(str(len(labels)))  # adapts if you change counts
for idx, label in enumerate(labels, start=1):
    print(f"{idx:0{order_width}d}_{label}")
