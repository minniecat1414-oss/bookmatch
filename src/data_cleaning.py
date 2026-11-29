
def clean_data(books, ratings, book_tags, tags):
    """
    Create cleaned copies of the datasets and remove exact duplicates.

    Args:
        books: Books DataFrame.
        ratings: Ratings DataFrame.
        book_tags: Book tags DataFrame.
        tags: Tags DataFrame.

    Returns:
        tuple: Cleaned copies of all four DataFrames.
    """

    books_clean = books.copy()
    ratings_clean = ratings.copy()
    book_tags_clean = book_tags.copy()
    tags_clean = tags.copy()

    # Remove exact duplicate rows
    book_tags_clean = book_tags_clean.drop_duplicates()

    return books_clean, ratings_clean, book_tags_clean, tags_clean
