import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Load sample dataset
df = pd.read_csv('metadata_sample.csv')

# Convert publish_time to datetime and extract year
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df = df.dropna(subset=['publish_time'])
df['year'] = df['publish_time'].dt.year

st.title("CORD-19 Research Analysis")
st.write("Advanced visualization of COVID-19 research publications.")

# --- Filters ---
st.sidebar.header("Filters")
years = st.sidebar.multiselect("Select Year(s):", sorted(df['year'].unique()), default=sorted(df['year'].unique()))
journals = st.sidebar.multiselect("Select Journal(s):", df['journal'].unique(), default=df['journal'].unique())

filtered_df = df[(df['year'].isin(years)) & (df['journal'].isin(journals))]

# --- Publications by Year ---
st.subheader("Publications by Year")
year_counts = filtered_df['year'].value_counts().sort_index()
fig, ax = plt.subplots()
sns.barplot(x=year_counts.index, y=year_counts.values, palette='viridis', ax=ax)
plt.xlabel("Year")
plt.ylabel("Number of Publications")
st.pyplot(fig)

# --- Top Journals ---
st.subheader("Top Journals")
top_journals = filtered_df['journal'].value_counts().head(10)
fig2, ax2 = plt.subplots()
sns.barplot(x=top_journals.values, y=top_journals.index, palette='magma', ax=ax2)
plt.xlabel("Number of Publications")
plt.ylabel("Journal")
st.pyplot(fig2)

# --- Top Authors ---
st.subheader("Top Authors")
# Split authors by comma if multiple authors exist
df_authors = filtered_df['abstract'].copy()  # Using abstract as placeholder for authors since sample dataset lacks authors
# In real dataset, replace 'abstract' with 'authors' column
st.write("Top authors data requires real 'authors' column. Using abstracts as placeholder.")

# --- Word Cloud of Abstracts ---
st.subheader("Word Cloud of Abstracts")
text = " ".join(filtered_df['abstract'].dropna().astype(str))
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)

fig3, ax3 = plt.subplots(figsize=(10,5))
ax3.imshow(wordcloud, interpolation='bilinear')
ax3.axis('off')
st.pyplot(fig3)

# --- Raw Data ---
st.subheader("Filtered Data")
st.dataframe(filtered_df)
