# Page Turners

## Exploring Book Popularity and Reader Appreciation Through Data Analysis

**Page Turners** is a Python data analysis project based on the
Goodbooks-10k dataset. It investigates book popularity and reader
appreciation, compares authors and Goodreads tags, and explores
publication trends over time.

The project combines data loading and cleaning, statistical analysis,
data visualization, a Jupyter Notebook, and an interactive Streamlit
dashboard.

## Research Questions

1.  Which books are the most popular according to the number of ratings?
2.  Are popular books also highly rated by readers?
3.  Which authors have the largest number of books in the dataset?
4.  Which selected Goodreads tags are most common, and how do average
    ratings vary across them?
5.  How do publication counts and average ratings vary by publication
    year?
6.  How do ratings of Stephen King's books vary across his publishing
    career?

## Dataset

The project uses four CSV files from the Goodbooks-10k dataset:

  -----------------------------------------------------------------------
  File                                Description
  ----------------------------------- -----------------------------------
  `books.csv`                         Book metadata, including titles,
                                      authors, publication years, average
                                      ratings and rating counts

  `ratings.csv`                       Individual user ratings

  `book_tags.csv`                     Associations between books and
                                      Goodreads tags

  `tags.csv`                          Goodreads tag identifiers and names
  -----------------------------------------------------------------------

The four files must be placed in the `data/` directory. The dataset
itself is not included in this repository. Obtain the data from its
original source and preserve the filenames shown above.

## Project Structure

``` text
page_turnerPP/
├── data/
│   ├── books.csv
│   ├── ratings.csv
│   ├── book_tags.csv
│   └── tags.csv
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── data_cleaning.py
│   ├── analysis.py
│   └── visualization.py
├── app.py
├── page_turners_analysis.ipynb
├── requirements.txt
├── README.md
└── .gitignore
```

The `.venv/` virtual environment is created locally and should not be
committed to Git.

## Installation

The project was developed using Python 3.10. Using a virtual environment
is recommended.

### 1. Clone the repository

``` bash
git clone <https://github.com/minniecat1414-oss/bookmatch>
cd page_turnerPP
```

### 2. Create and activate a virtual environment

**Windows PowerShell**

``` powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

``` bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If Streamlit is not included in `requirements.txt`, install it with:

``` bash
pip install streamlit
```

## Running the Project

### Streamlit Dashboard

From the project's root directory, run:

``` bash
python -m streamlit run app.py
```

Streamlit prints a local address in the terminal. Open that address in a
web browser; it is usually `http://localhost:8501`.

The dashboard contains five sections:

-   **Overview** --- dataset summary, a preview of selected book
    information, and a search by book title.
-   **Popularity & Ratings** --- configurable Top 5, Top 10 or Top 20
    rankings, a minimum-ratings threshold, and Pearson and Spearman
    correlation measures.
-   **Authors** --- comparisons of prolific and highly rated authors,
    plus a Stephen King career case study.
-   **Genres & Tags** --- popular Goodreads tags and average ratings for
    selected tags.
-   **Publication Trends** --- publication counts and average ratings by
    year.

### Jupyter Notebook

From the project root, start Jupyter:

``` bash
jupyter notebook
```

Open `page_turners_analysis.ipynb` and run the cells in order.

## Methodology

### Data loading and cleaning

The four CSV files are loaded into pandas DataFrames by
`src/data_loader.py`. The cleaning workflow in `src/data_cleaning.py`
creates copies of the input DataFrames and removes exact duplicate rows
from `book_tags`. Missing values are retained where possible and
excluded from analyses that require the missing field.

### Popularity and reader appreciation

-   **Popularity** is measured primarily by `ratings_count`, the number
    of ratings a book has received.
-   **Reader appreciation** is measured by `average_rating`.
-   A minimum number of ratings can be applied to reduce the influence
    of books with very few ratings in ranking comparisons.
-   Pearson and Spearman correlation coefficients are used to examine
    the association between popularity and average rating. Correlation
    does not imply causation.

### Author analysis

Author names recorded in the book metadata are used to compare the
number of books and average ratings associated with authors. Some
records credit multiple contributors in one author field, so
author-level counts should be interpreted in the context of the
dataset's contributor information.

### Goodreads tags

The project examines frequently used Goodreads tags and compares average
ratings across a selected set, including fiction, fantasy, young adult,
classics, romance, mystery, non-fiction, historical fiction, science
fiction, paranormal and contemporary.

Goodreads tags are user-generated labels. They are not official or
mutually exclusive genres, and one book may have multiple tags.

### Publication trends

Publication years are used to examine the number of books represented in
the dataset and average ratings by year. Records without a valid
publication year are excluded from year-based analyses. Historical years
are retained as represented in the source data.

### Stephen King case study

The dashboard includes a focused analysis of Stephen King's books. It
uses books with a known publication year and applies a configurable
minimum number of ratings. The chart compares average ratings across
publication years. The selected threshold and available records
determine which books are included.

## Selected Findings

The following findings are based on the analyses performed during
project development. They describe this dataset and should not be
generalized to all books or readers.

-   *The Hunger Games* has the largest `ratings_count` among the books
    in the analysed dataset, with 4,780,653 ratings.
-   *The Complete Calvin and Hobbes* has the highest average rating
    among books with at least 10,000 ratings in the reported ranking, at
    approximately 4.82.
-   The relationship between popularity and average rating is very weak
    in the book-level analysis. The calculated Pearson correlation is
    approximately **0.045**, while the Spearman correlation is
    approximately **0.079**.
-   James Patterson and Stephen King are among the most prolific authors
    represented in the analysed data.
-   Among the selected Goodreads tags, fantasy has the highest average
    rating in the reported comparison, at approximately **4.06**.
-   The Stephen King case study shows variation in ratings across
    publication years rather than a clear linear upward or downward
    pattern.

Exact values may vary if the source data, cleaning rules, or analysis
thresholds change.

## Tools and Libraries

-   **Python 3.10** --- programming language
-   **pandas** --- data loading, cleaning, grouping and transformation
-   **NumPy** --- numerical operations
-   **Matplotlib** and **Seaborn** --- data visualization
-   **Streamlit** --- interactive dashboard
-   **Jupyter Notebook** --- exploratory analysis and presentation of
    Results

## Conclusion
The analysis shows that popularity and reader appreciation are related
but distinct aspects of book performance in the Goodbooks-10k dataset.
Books such as The Hunger Games attract very large numbers of ratings,
while the highest average ratings are not necessarily associated with
the most popular titles. The very weak Pearson and Spearman correlations
found in this analysis support the conclusion that a book receiving more
ratings does not automatically mean that it receives a higher average
rating.

The author and Goodreads tag analyses reveal differences in the books
and contributors represented in the dataset. However, tag results should
be interpreted carefully because Goodreads tags are user-generated, can
overlap, and do not represent official or exclusive genres. The
publication-year analysis and the Stephen King case study also show
variation over time, but they do not establish that publication year
causes differences in reader ratings.

Overall, Page Turners demonstrates how Python data analysis can be used
to explore a large book-rating dataset, identify patterns, compare
groups, and communicate findings through visualizations and an
interactive dashboard. The results are useful for understanding the
Goodbooks-10k sample, while the dataset's coverage and user-generated
information limit how far the conclusions can be generalized.

## Limitations

-   Goodbooks-10k is a specific dataset and is not a complete
    representation of all books or readers.
-   Rating counts and average ratings reflect the Goodreads activity
    recorded in the dataset.
-   User-generated tags can overlap and may be applied inconsistently.
-   A high number of ratings indicates popularity in this dataset, not
    necessarily higher reader appreciation.
-   Publication-year comparisons may be affected by differences in the
    number of books available for each year.
-   Correlation measures association and does not establish causation.
-   Author comparisons depend on how contributors are recorded in the
    source data.

## Reproducibility

To reproduce the analysis:

1.  Use the same Goodbooks-10k source files.
2.  Place all four CSV files in the `data/` directory with the expected
    filenames.
3.  Install the dependencies listed in `requirements.txt`.
4.  Run the notebook or launch the Streamlit dashboard from the project
    root.

## Author
Alina Usserbayeva
Coding for Data Science and Data Management(Python module)--- Page Turners


