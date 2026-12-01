def train(text):
    byte_tok = text.enc("utf-8")
    return byte_tok


train("hi i am ankur")


def get_stats(text):
    byte_tok = text.encode("utf-8")
    stats = {}
    for i in range(len(byte_tok)-1):
        pair = (byte_tok[i], byte_tok[i+1])
        if pair in stats:
            stats[pair] += 1
        else:
            stats[pair] = 1

    return stats
