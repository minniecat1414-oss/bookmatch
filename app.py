import streamlit as st
import pandas as pd

from src.data_loader import load_data
from src.data_cleaning import clean_data
from src.analysis import (
    create_rating_summary,
    merge_book_ratings,
    analyze_popularity,
    analyze_authors,
    analyze_tags,
    analyze_publication_years,
)


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Page Turners",
    page_icon="📚",
    layout="wide",
)

st.title("📚 Page Turners")
st.subheader("Exploring Book Popularity and Reader Appreciation")
st.markdown(
    """
    An interactive exploration of the Goodbooks-10k dataset:
    book popularity, reader appreciation, authors, Goodreads tags,
    and publication trends.
    """
)


# ==================================================
# LOAD AND PREPARE DATA
# ==================================================

@st.cache_data
def prepare_data():
    books, ratings, book_tags, tags = load_data()

    books, ratings, book_tags, tags = clean_data(
        books, ratings, book_tags, tags
    )

    rating_summary = create_rating_summary(ratings)
    books_analysis = merge_book_ratings(books, rating_summary)

    return books, ratings, book_tags, tags, books_analysis


try:
    (
        books,
        ratings,
        book_tags,
        tags,
        books_analysis,
    ) = prepare_data()
except Exception as error:
    st.error(f"Could not load the project data: {error}")
    st.info(
        "Check that the four CSV files are in the project's data/ folder "
        "and that the src modules are present."
    )
    st.stop()


# ==================================================
# NAVIGATION
# ==================================================

overview_tab, popularity_tab, authors_tab, tags_tab, trends_tab = st.tabs(
    [
        "Overview",
        "Popularity & Ratings",
        "Authors",
        "Genres & Tags",
        "Publication Trends",
    ]
)


# ==================================================
# 1. OVERVIEW + BOOK SEARCH
# ==================================================

with overview_tab:
    st.header("Dataset Overview")

    author_count = (
        books_analysis["authors"]
        .dropna()
        .astype(str)
        .str.split(", ")
        .explode()
        .nunique()
    )

    col1, col2, col3 = st.columns(3)
    col1.metric("Books", f"{len(books):,}")
    col2.metric("Ratings", f"{len(ratings):,}")
    col3.metric("Distinct credited authors", f"{author_count:,}")

    st.divider()
    st.subheader("Dataset Preview")

    preview_columns = [
        "title",
        "authors",
        "average_rating",
        "ratings_count",
        "original_publication_year",
    ]
    available_preview_columns = [
        column for column in preview_columns if column in books.columns
    ]

    st.dataframe(
        books[available_preview_columns].head(10),
        use_container_width=True,
        hide_index=True,
    )

    st.divider()
    st.subheader("Find a Book")

    search_query = st.text_input(
        "Search by book title",
        placeholder="Start typing a title...",
        key="book_title_search",
    )

    if search_query.strip():
        search_results = books_analysis[
            books_analysis["title"]
            .fillna("")
            .str.contains(search_query.strip(), case=False, regex=False)
        ]

        if search_results.empty:
            st.warning("No books matched your search.")
        else:
            st.caption(f"Found {len(search_results):,} matching books.")
            search_columns = [
                "title",
                "authors",
                "average_rating",
                "ratings_count",
                "original_publication_year",
            ]
            search_columns = [
                column for column in search_columns
                if column in search_results.columns
            ]
            st.dataframe(
                search_results[search_columns].head(100),
                use_container_width=True,
                hide_index=True,
            )
            if len(search_results) > 100:
                st.caption("Showing the first 100 matching results.")

    st.divider()
    st.subheader("Research Questions")
    st.markdown(
        """
        - Which books are the most popular?
        - Are popular books also highly rated?
        - Which authors have published the most books?
        - Which Goodreads tags are most common?
        - How have publication patterns changed over time?
        """
    )


# ==================================================
# 2. POPULARITY & RATINGS
# ==================================================

with popularity_tab:
    st.header("Book Popularity and Reader Appreciation")

    controls_col1, controls_col2 = st.columns(2)

    with controls_col1:
        top_n = st.selectbox(
            "Number of books to display",
            options=[5, 10, 20],
            index=1,
            key="top_n_books",
        )

    with controls_col2:
        max_rating_count = int(
            max(books_analysis["ratings_count"].max(), 1)
        )
        min_ratings = st.number_input(
            "Minimum number of ratings",
            min_value=0,
            max_value=max_rating_count,
            value=min(10000, max_rating_count),
            step=1000,
            key="minimum_ratings",
        )

    st.caption(
        "The minimum-rating threshold helps avoid ranking books "
        "that have received very few reader ratings."
    )

    try:
        top_popular, top_rated, pearson, spearman = analyze_popularity(
            books_analysis,
            min_ratings=int(min_ratings),
            top_n=int(top_n),
        )
    except Exception as error:
        st.error(f"Could not calculate the popularity analysis: {error}")
    else:
        col1, col2 = st.columns(2)
        col1.metric("Pearson correlation", f"{pearson:.3f}")
        col2.metric("Spearman correlation", f"{spearman:.3f}")

        st.divider()
        st.subheader(f"Top {top_n} Most Popular Books")

        st.dataframe(
            top_popular[
                ["title", "ratings_count", "average_rating"]
            ],
            use_container_width=True,
            hide_index=True,
        )

        st.bar_chart(
            top_popular.set_index("title")["ratings_count"]
        )

        st.divider()
        st.subheader(f"Top {top_n} Highest-Rated Books")

        st.dataframe(
            top_rated[
                ["title", "average_rating", "ratings_count"]
            ],
            use_container_width=True,
            hide_index=True,
        )

        st.bar_chart(
            top_rated.set_index("title")["average_rating"]
        )

        st.info(
            "Correlation measures the association between popularity "
            "and average rating. A value close to zero indicates a "
            "very weak relationship, not that one variable causes the other."
        )


# ==================================================
# 3. AUTHORS + STEPHEN KING CASE STUDY
# ==================================================

with authors_tab:
    st.header("Author Analysis")

    try:
        authors_df, most_prolific, highest_rated = analyze_authors(
            books_analysis
        )
    except Exception as error:
        st.error(f"Could not calculate the author analysis: {error}")
    else:
        st.subheader("Most Prolific Authors")
        st.dataframe(
            most_prolific,
            use_container_width=True,
            hide_index=True,
        )
        st.bar_chart(
            most_prolific.set_index("authors")["books_count"]
        )

        st.divider()
        st.subheader("Highest-Rated Authors")
        st.dataframe(
            highest_rated,
            use_container_width=True,
            hide_index=True,
        )
        st.bar_chart(
            highest_rated.set_index("authors")["average_rating"]
        )

    # Stephen King case study
    st.divider()
    st.header("Stephen King: A Career Case Study")
    st.markdown(
        """
        This case study explores how the average reader rating of
        Stephen King's books varies across publication years.
        To make comparisons more reliable, the chart includes books
        with at least 10,000 ratings and a known publication year.
        """
    )

    king_min_ratings = st.number_input(
        "Minimum ratings for Stephen King books",
        min_value=0,
        max_value=int(max(books_analysis["ratings_count"].max(), 1)),
        value=10000,
        step=1000,
        key="king_min_ratings",
    )

    king_books = books_analysis[
        books_analysis["authors"]
        .fillna("")
        .str.split(", ")
        .apply(lambda author_list: "Stephen King" in author_list)
    ].copy()

    king_books = king_books.dropna(
        subset=["original_publication_year", "average_rating", "ratings_count"]
    )

    king_books = king_books[
        king_books["ratings_count"] >= king_min_ratings
    ].sort_values("original_publication_year")

    if king_books.empty:
        st.warning(
            "No Stephen King books match this threshold. "
            "Try lowering the minimum number of ratings."
        )
    else:
        king_col1, king_col2, king_col3 = st.columns(3)
        king_col1.metric("Books included", f"{len(king_books):,}")
        king_col2.metric(
            "Average rating",
            f"{king_books['average_rating'].mean():.2f}",
        )
        king_col3.metric(
            "Rating range",
            f"{king_books['average_rating'].min():.2f}–"
            f"{king_books['average_rating'].max():.2f}",
        )

        st.subheader("Stephen King Books by Publication Year")

        king_chart = king_books[
            ["original_publication_year", "average_rating", "title"]
        ].copy()

        king_chart["original_publication_year"] = (
            king_chart["original_publication_year"].astype(int).astype(str)
        )

        st.line_chart(
            king_chart.set_index("original_publication_year")["average_rating"]
        )

        st.dataframe(
            king_books[
                [
                    "title",
                    "original_publication_year",
                    "average_rating",
                    "ratings_count",
                ]
            ],
            use_container_width=True,
            hide_index=True,
        )

        if len(king_books) >= 2:
            king_correlation = king_books[
                ["original_publication_year", "average_rating"]
            ].corr().iloc[0, 1]
            st.metric(
                "Correlation: publication year vs rating",
                f"{king_correlation:.3f}",
            )


# ==================================================
# 4. GOODREADS TAGS
# ==================================================

with tags_tab:
    st.header("Goodreads Tags")

    try:
        merged_tags, popular_tags, genre_summary = analyze_tags(
            book_tags,
            tags,
            books_analysis,
        )
    except Exception as error:
        st.error(f"Could not calculate the tag analysis: {error}")
    else:
        st.subheader("Most Popular Goodreads Tags")
        st.dataframe(
            popular_tags,
            use_container_width=True,
            hide_index=True,
        )

        st.bar_chart(
            popular_tags.head(10).set_index("tag_name")["total_count"]
        )

        st.divider()
        st.subheader("Average Ratings by Selected Tag")
        st.dataframe(
            genre_summary,
            use_container_width=True,
            hide_index=True,
        )

        st.caption(
            "Goodreads tags are user-generated labels. They should not "
            "be interpreted as official or mutually exclusive genres."
        )


# ==================================================
# 5. PUBLICATION TRENDS
# ==================================================

with trends_tab:
    st.header("Publication Trends")

    try:
        publication_counts, year_rating_summary, year_correlation = (
            analyze_publication_years(books_analysis)
        )
    except Exception as error:
        st.error(f"Could not calculate publication trends: {error}")
    else:
        st.metric(
            "Correlation: publication year vs average rating",
            f"{year_correlation:.3f}",
        )

        st.caption(
            "This correlation describes a linear association in the "
            "book-level data; it does not establish causation."
        )

        st.divider()
        st.subheader("Number of Books Published by Year")
        st.line_chart(
            publication_counts.set_index(
                "original_publication_year"
            )["books_count"]
        )

        st.divider()
        st.subheader("Average Rating by Publication Year")
        st.line_chart(
            year_rating_summary.set_index(
                "original_publication_year"
            )["average_rating"]
        )


# ==================================================
# FOOTER
# ==================================================

st.divider()
st.caption(
    "Page Turners | Data Analysis Project | Goodbooks-10k Dataset"
)
