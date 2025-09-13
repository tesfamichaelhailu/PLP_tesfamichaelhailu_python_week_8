# CORD-19 Research Analysis

This project analyzes COVID-19 research publications using a **sample of the CORD-19 metadata** and creates an interactive **Streamlit web application** to visualize insights.

## Features

- Publications by year (bar chart)
- Top journals by number of publications
- Word cloud of abstracts
- Filter by year and journal
- Interactive table showing filtered data

## Dataset

We use a **sample CSV file** (`metadata_sample.csv`) from the CORD-19 dataset.  
Columns included:

- `paper_id`
- `title`
- `abstract`
- `journal`
- `publish_time`

> For the full dataset, you can download it from [CORD-19 Kaggle](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge).

## Requirements

- Python 3.7+
- pandas
- matplotlib
- seaborn
- streamlit
- wordcloud

Install required packages:

```bash
pip install pandas matplotlib seaborn streamlit wordcloud
```
