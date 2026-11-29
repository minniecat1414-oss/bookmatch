
def create_rating_summary(ratings):
    """
    Calculate the average rating and number of ratings for each book.

    Args:
        ratings: DataFrame containing individual user ratings.

    Returns:
        DataFrame with one row per book and rating statistics.
    """

    rating_summary = (
        ratings.groupby("book_id")
        .agg(
            sample_average_rating=("rating", "mean"),
            sample_rating_count=("rating", "count")
        )
        .reset_index()
    )

    return rating_summary


def merge_book_ratings(books, rating_summary):
    """
    Merge book information with calculated rating statistics.

    Args:
        books: DataFrame containing book information.
        rating_summary: DataFrame containing rating statistics.

    Returns:
        DataFrame combining book information and rating statistics.
    """

    books_analysis = books.merge(
        rating_summary,
        on="book_id",
        how="left",
        validate="one_to_one"
    )

    return books_analysis

def analyze_popularity(books_analysis, min_ratings=10000, top_n=10):
    """
    Analyze book popularity and reader appreciation.

    Popularity is measured by the number of ratings,
    while appreciation is measured by the average rating.

    Args:
        books_analysis: DataFrame containing book information.
        min_ratings: Minimum number of ratings for top-rated books.
        top_n: Number of books to return in each ranking.

    Returns:
        tuple: Most popular books, highest-rated books,
        Pearson correlation and Spearman correlation.
    """

    # Most popular books
    popular_books = (
        books_analysis
        .sort_values("ratings_count", ascending=False)
        .head(top_n)
    )

    # Highest-rated books with a minimum number of ratings
    sufficiently_rated = books_analysis[
        books_analysis["ratings_count"] >= min_ratings
    ]

    top_rated_books = (
        sufficiently_rated
        .sort_values("average_rating", ascending=False)
        .head(top_n)
    )

    # Correlation between popularity and appreciation
    pearson_corr = books_analysis[
        ["ratings_count", "average_rating"]
    ].corr(method="pearson").iloc[0, 1]

    spearman_corr = books_analysis[
        ["ratings_count", "average_rating"]
    ].corr(method="spearman").iloc[0, 1]

    return popular_books, top_rated_books, pearson_corr, spearman_corr

def analyze_authors(books_analysis, min_books=5, top_n=10):
    """
    Analyze authors based on the number and average rating of their books.

    Args:
        books_analysis: DataFrame containing book information.
        min_books: Minimum number of books required for the top-rated ranking.
        top_n: Number of authors to return in each ranking.

    Returns:
        tuple: Author-book DataFrame, most prolific authors,
        and highest-rated authors.
    """

    # Select relevant columns
    authors_df = books_analysis[
        ["title", "authors", "average_rating", "ratings_count"]
    ].copy()

    # Split multiple credited authors into separate rows
    authors_df["authors"] = authors_df["authors"].str.split(", ")
    authors_df = authors_df.explode("authors")

    # Remove rows without author names
    authors_df = authors_df.dropna(subset=["authors"])

    # Calculate statistics for each author
    author_summary = (
        authors_df.groupby("authors")
        .agg(
            books_count=("title", "count"),
            average_rating=("average_rating", "mean")
        )
        .reset_index()
    )

    # Authors with the largest number of books
    most_prolific_authors = (
        author_summary
        .sort_values("books_count", ascending=False)
        .head(top_n)
    )

    # Highest-rated authors with a minimum number of books
    highest_rated_authors = (
        author_summary[
            author_summary["books_count"] >= min_books
        ]
        .sort_values("average_rating", ascending=False)
        .head(top_n)
    )

    return authors_df, most_prolific_authors, highest_rated_authors


def analyze_tags(book_tags, tags, books_analysis, min_ratings=10000):
    """
    Analyze Goodreads tags and compare book ratings.
    """

    # Merge tag IDs with their names
    book_tags_merged = book_tags.merge(
        tags,
        on="tag_id",
        how="left",
        validate="many_to_one"
    )

    # Calculate the most popular tags
    popular_tags = (
        book_tags_merged.groupby("tag_name")
        .agg(
            total_count=("count", "sum"),
            books_count=("goodreads_book_id", "nunique")
        )
        .reset_index()
        .sort_values("total_count", ascending=False)
    )

    # Select book-related tags
    genre_tags = [
        "fiction",
        "fantasy",
        "young-adult",
        "classics",
        "romance",
        "mystery",
        "non-fiction",
        "historical-fiction",
        "science-fiction",
        "sci-fi",
        "paranormal",
        "contemporary"
    ]

    # Merge tags with book ratings
    genre_ratings = book_tags_merged.merge(
        books_analysis[
            ["goodreads_book_id", "average_rating", "ratings_count"]
        ],
        on="goodreads_book_id",
        how="inner",
        validate="many_to_one"
    )

    # Filter selected tags and sufficiently rated books
    genre_ratings = genre_ratings[
        (genre_ratings["tag_name"].isin(genre_tags)) &
        (genre_ratings["ratings_count"] >= min_ratings)
    ]

    # Calculate rating statistics by tag
    genre_summary = (
        genre_ratings.groupby("tag_name")
        .agg(
            average_rating=("average_rating", "mean"),
            books_count=("goodreads_book_id", "nunique"),
            total_tag_count=("count", "sum")
        )
        .reset_index()
        .sort_values("average_rating", ascending=False)
    )

    return book_tags_merged, popular_tags, genre_summary


def analyze_publication_years(books_analysis, min_books=20):
    """
    Analyze book publication trends and ratings over time.

    Args:
        books_analysis: DataFrame containing book information.
        min_books: Minimum number of books required for yearly averages.

    Returns:
        tuple: Books per year, yearly rating summary,
        and book-level correlation.
    """

    # Exclude books with missing publication years
    books_by_year = books_analysis.dropna(
        subset=["original_publication_year"]
    ).copy()

    # Count books published each year
    publication_counts = (
        books_by_year.groupby("original_publication_year")
        .agg(books_count=("book_id", "nunique"))
        .reset_index()
        .sort_values("original_publication_year")
    )

    # Calculate average rating for each publication year
    year_rating_summary = (
        books_by_year.groupby("original_publication_year")
        .agg(
            average_rating=("average_rating", "mean"),
            books_count=("book_id", "nunique")
        )
        .reset_index()
    )

    # Keep years with enough books
    year_rating_summary = year_rating_summary[
        year_rating_summary["books_count"] >= min_books
    ]

    # Calculate correlation at individual book level
    year_rating_correlation = books_by_year[
        ["original_publication_year", "average_rating"]
    ].corr().iloc[0, 1]

    return publication_counts, year_rating_summary, year_rating_correlation
