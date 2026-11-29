
from pathlib import Path
import pandas as pd


def load_data():
    """
    Load the four Goodbooks-10k datasets.

    Returns:
        tuple: Books, ratings, book tags and tags DataFrames.
    """
    project_root = Path(__file__).resolve().parent.parent
    data_dir = project_root / "data"

    books = pd.read_csv(data_dir / "books.csv")
    ratings = pd.read_csv(data_dir / "ratings.csv")
    book_tags = pd.read_csv(data_dir / "book_tags.csv")
    tags = pd.read_csv(data_dir / "tags.csv")

    return books, ratings, book_tags, tags


def analyze_tags(book_tags, tags, books_analysis, min_ratings=10000):
    """
    Analyze Goodreads tags and compare book ratings across selected tags.

    Args:
        book_tags: DataFrame linking books to tags.
        tags: DataFrame containing tag names.
        books_analysis: DataFrame containing book information and ratings.
        min_ratings: Minimum number of ratings required for book inclusion.

    Returns:
        tuple: Merged tags, most popular tags, and rating statistics by tag.
    """

    # Merge tag IDs with their names
    book_tags_merged = book_tags.merge(
        tags,
        on="tag_id",
        how="left",
        validate="many_to_one"
    )

    # Find the most popular tags
    popular_tags = (
        book_tags_merged.groupby("tag_name")
        .agg(
            total_count=("count", "sum"),
            books_count=("goodreads_book_id", "nunique")
        )
        .reset_index()
        .sort_values("total_count", ascending=False)
    )

    # Select book-related tags for comparison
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

    # Keep selected tags and sufficiently rated books
    genre_ratings = genre_ratings[
        (genre_ratings["tag_name"].isin(genre_tags)) &
        (genre_ratings["ratings_count"] >= min_ratings)
    ]

    # Calculate average rating for each tag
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


def analyze_tags(book_tags, tags, books_analysis, min_ratings=10000):
    """
    Analyze Goodreads tags and compare book ratings across selected tags.
    """

    book_tags_merged = book_tags.merge(
        tags,
        on="tag_id",
        how="left",
        validate="many_to_one"
    )

    popular_tags = (
        book_tags_merged.groupby("tag_name")
        .agg(
            total_count=("count", "sum"),
            books_count=("goodreads_book_id", "nunique")
        )
        .reset_index()
        .sort_values("total_count", ascending=False)
    )

    genre_tags = [
        "fiction", "fantasy", "young-adult", "classics",
        "romance", "mystery", "non-fiction",
        "historical-fiction", "science-fiction", "sci-fi",
        "paranormal", "contemporary"
    ]

    genre_ratings = book_tags_merged.merge(
        books_analysis[
            ["goodreads_book_id", "average_rating", "ratings_count"]
        ],
        on="goodreads_book_id",
        how="inner",
        validate="many_to_one"
    )

    genre_ratings = genre_ratings[
        (genre_ratings["tag_name"].isin(genre_tags)) &
        (genre_ratings["ratings_count"] >= min_ratings)
    ]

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
