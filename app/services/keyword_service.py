import yake

kw_extractor = yake.KeywordExtractor(
    lan="en",
    n=1,
    dedupLim=0.9,
    top=5
)

def extract_keywords(text: str):

    keywords = kw_extractor.extract_keywords(text)

    keyword_list = []

    for keyword, score in keywords:
        keyword_list.append(keyword)

    return ", ".join(keyword_list)