tokens = text.encode("utf-8")
tokens = list(map(int,tokens))

def get_stats(byte_ids):
    counts = {}
    for pair in zip(byte_ids, byte_ids[1:]):
        if pair in counts:
            counts[pair] += 1
        else:
            counts[pair] = 1
    return counts

def merge(ids, top_pair, token_id):
    new_ids = []
    i = 0
    while i < len(ids):
        if i < len(ids) - 1 and (ids[i],ids[i+1]) == top_pair:
            new_ids.append(token_id)
            i+=2
        else:
            new_ids.append(ids[i])
            i+=1
    return new_ids

vocab_size = 276
merge_count = vocab_size - 256
ids = list(tokens)
merges = {}

for i in range(merge_count):
    token_id = 255 + i + 1
    stats = get_stats(ids)
    top_pair = max(stats, key=stats.get)
    ids = merge(ids, top_pair, token_id)
    merges[top_pair] = token_id

vocab = {i: bytes([i]) for i in range(256)}

for (p0,p1), token_id in merges.items():
    vocab[token_id] = vocab[p0] + vocab[p1]

def decode(ids):
    token_byte_list = []
    for id in ids:
        token_byte_list.append(vocab[id])
    token_byte_list_mod = bytes(token_byte_list)
    return ''.join(token_byte_list_mod).decode("utf-8")

def encode(text):
    tokens = list(text.encode("utf-8"))
    while len(tokens) >= 2:
        stats = get_stats(tokens) #stats have all consective pairs of bytes
        candidates = [pair for pair in stats if pair in merges]
        if not candidates:
            break
        pair = min(candidates, key=lambda p: merges[p])
        tokens = merge(tokens, pair, vocab[pair])
    return tokens
