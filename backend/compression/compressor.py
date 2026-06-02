def compress_chunks(chunks, max_chars=300):
    compressed = []

    for chunk in chunks:
        original = len(chunk["text"])
        compressed_text = chunk["text"][:max_chars]

        print(f"Original Length: {original}")
        print(f"Compressed Length: {len(compressed_text)}")

        compressed.append({
            **chunk,
            "text": compressed_text
        })

    return compressed