reviews = [
    "This product is amazing",
    "The service was terrible",
    "I really love this product",
    "The delivery was very bad",
    "The quality is excellent",
    # "The quality is not good"
]


positive_words = ["amazing", "love", "excellent", "good"]

negative_words = ["terrible", "bad", "poor", "worst"]


# sentiment classifier


def analyze_sentiment(review):

    words = review.lower().split()

    positive_count = 0
    negative_count = 0

    for word in words:
        if word in positive_words:
            positive_count += 1

        if word in negative_words:
            negative_count += 1

    if positive_count > negative_count:
        return "Positive"

    elif negative_count > positive_count:
        return "Negative"

    else:
        return "Neutral"


for review in reviews:
    result = analyze_sentiment(review)

    print(review, "->", result)