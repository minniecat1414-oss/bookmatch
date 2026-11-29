import matplotlib.pyplot as plt
import seaborn as sns

def plot_popularity_vs_rating(reliable_books):
    """
    Plot the relationship between book popularity and reader appreciation.

    Args:
        reliable_books: DataFrame containing books with at least
                        10,000 ratings.
    """

    plt.figure(figsize=(12, 7))

    sns.scatterplot(
        data=reliable_books,
        x="ratings_count",
        y="average_rating",
        alpha=0.4
    )

    plt.xscale("log")

    plt.title("Book Popularity vs Reader Appreciation")
    plt.xlabel("Number of Ratings (log scale)")
    plt.ylabel("Average Rating")

    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

def plot_top_authors(most_prolific_authors):
    """
    Plot the authors with the highest number of books.

    Args:
        most_prolific_authors: DataFrame containing the most prolific authors.
    """

    plt.figure(figsize=(12, 7))

    sns.barplot(
        data=most_prolific_authors,
        x="books_count",
        y="authors"
    )

    plt.title("Top 10 Most Prolific Authors")
    plt.xlabel("Number of Books")
    plt.ylabel("Author")

    plt.tight_layout()
    plt.show()

def plot_top_rated_authors(highest_rated_authors):
    """
    Plot authors with the highest average book ratings.

    Args:
        highest_rated_authors: DataFrame containing the highest rated authors.
    """

    plt.figure(figsize=(12, 7))

    sns.barplot(
        data=highest_rated_authors,
        x="average_rating",
        y="authors"
    )

    plt.title("Top 10 Highest Rated Authors")
    plt.xlabel("Average Rating")
    plt.ylabel("Author")

    plt.xlim(4.0, 5.0)
    plt.tight_layout()
    plt.show()

def plot_popular_tags(popular_tags):
    """
    Plot the most frequently used Goodreads tags.

    Args:
        popular_tags: DataFrame containing the most popular tags.
    """

    plt.figure(figsize=(12, 7))

    sns.barplot(
        data=popular_tags.head(10),
        x="tag_count",
        y="tag_name"
    )

    plt.title("Top 10 Most Popular Goodreads Tags")
    plt.xlabel("Number of Tag Uses")
    plt.ylabel("Tag")

    plt.tight_layout()
    plt.show()

def plot_popular_tags(popular_tags):
    """
    Plot the most frequently used Goodreads tags.

    Args:
        popular_tags: DataFrame containing the most popular tags.
    """

    plt.figure(figsize=(12, 7))

    sns.barplot(
        data=popular_tags.head(10),
        x="total_count",
        y="tag_name"
    )

    plt.title("Top 10 Most Popular Goodreads Tags")
    plt.xlabel("Number of Tag Uses")
    plt.ylabel("Tag")

    plt.tight_layout()
    plt.show()

def plot_publication_years(publication_counts):
    """
    Plot the number of books published in each year.

    Args:
        publication_counts: DataFrame containing publication year counts.
    """

    plt.figure(figsize=(14, 7))

    sns.lineplot(
        data=publication_counts,
        x="original_publication_year",
        y="books_count"
    )

    plt.title("Number of Books Published Over Time")
    plt.xlabel("Publication Year")
    plt.ylabel("Number of Books")

    plt.tight_layout()
    plt.show()

def plot_average_rating_by_year(year_rating_summary):
    """
    Plot the average book rating for each publication year.

    Args:
        year_rating_summary: DataFrame containing average ratings by year.
    """

    plt.figure(figsize=(14, 7))

    sns.lineplot(
        data=year_rating_summary,
        x="original_publication_year",
        y="average_rating"
    )

    plt.title("Average Book Rating by Publication Year")
    plt.xlabel("Publication Year")
    plt.ylabel("Average Rating")

    plt.ylim(3.0, 5.0)
    plt.tight_layout()
    plt.show()