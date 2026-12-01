tokens = text.encode("utf-8")
tokens = list(map(int,tokens))

def get_stats(byte_ids):
    counts = {}
    for pair in zip(byte_ids, byte_ids[1:]):
        if pair in stats:
            counts[pair] += 1
        else:
            counts[pair] = 1
    return counts

stats = get_stats(tokens)

def train(text):
    byte_tok = text.enc("utf-8")
    return byte_tok


train("hi i am ankur")
