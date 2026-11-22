def remove_stopwords(tokens: list, stopwords: list) -> list:
    """
    Returns a list of tokens.
    """

    output = [word for word in tokens 
              if word not in stopwords]

    return output