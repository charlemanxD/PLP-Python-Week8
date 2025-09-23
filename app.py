import streamlit as st
import pandas as pd
from wordcloud import WordCloud

# ######## A N A L Y S I S   F O R   V I S U A L I Z A T I O N S  I N   S T R E A M L I T ############

# Load & Read data as a pandas DataFrame
df = pd.read_csv("metadata.csv")

# Remove columns with many missing values
df_cleaned = df.drop(columns=['mag_id', 'who_covidence_id', 'arxiv_id' ,'s2_id'], index=0)

# Display cleaned data
# print(df_cleaned.head())

# Convert 'publish_time' column to datetime format
to_datetime = pd.to_datetime(df_cleaned['publish_time'], format='ISO8601')

# Check the data type of 'publish_time' column
# df_cleaned.info()

# Extract the 'year' from 'publish_time' column & create a new column 'publication_year' for time-based analysis
df_cleaned['publication_year'] = to_datetime.dt.year

# check if the new column exists
# df_cleaned.head()


# Count Publication per year
publication_per_year = df_cleaned['publication_year'].value_counts().sort_index()
# publication_per_year

# Top journals publishing COVID-19 research
top_journals = df_cleaned.groupby(['journal', 'publication_year'])['journal'].value_counts().nlargest()
# print(top_journals)

# Split 'titles' into individual words and convert to lowercase
all_words = df_cleaned['title'].str.lower().str.split(expand=True).stack()
# all_words.head()

# Find most frequent words in titles (using simple word frequency)
words_frequencies = all_words.value_counts().head()
# words_frequencies

# Combine text into a single string
all_text = ' '.join(all_words)
# all_text

# word cloud
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(all_text)

# Paper counts by source
paper_counts = df_cleaned['source_x'].value_counts()


# ############ A P P   S E C T I O N ##################

# Create a basic layout with title and description
st.title("Streamlit App @ CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers")

# Display visualizations in the app

# Plot number of publications over time
st.title('Publications over time')
st.line_chart(publication_per_year)

# word cloud of paper titles
st.title('Word Cloud of Text Data')
st.image(wordcloud.to_array(), caption='Word Cloud', use_container_width=True)


# Plot distribution of paper counts by source
st.title('Paper count by source')
st.bar_chart(paper_counts)

# Show sample of the data
st.title('Sample data')
st.dataframe(df_cleaned.head())