def word_count_dict(sentences: list) -> dict:
    """
    Returns a dictionary of token counts.
    """

    output = {}

    for arr in sentences:
        for word in arr:
            if word in output:
                output[word] += 1
            else:
                output[word] = 1
                
    return output