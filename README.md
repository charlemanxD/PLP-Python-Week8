### PLP-Python-Week8

# Python Final project - `Frameworks`

## Simple exploration of COVID-19 research papers

For this project, I used Python and its scientific libraries to perform data analysis and visualization. The methodology followed these key steps:

**Data Cleaning and Preprocessing**: I used the Pandas library to load the dataset into a DataFrame. The data was then cleaned by handling missing values, standardizing formats (e.g., converting publication dates to datetime objects), and ensuring data integrity.

**Data Analysis and Visualization**: Using Pandas, I performed exploratory data analysis (EDA) to summarize the main characteristics of the dataset. This involved:

**Time-Series Analysis**: I analyzed the number of publications over time to identify trends, using visualizations to show the growth in academic output.

**Source and Keyword Analysis**: I identified the most common publication sources and extracted frequent keywords from the Title data to understand the most popular topics.

**Interactive Application Development**: I used Matplotlib to create static visualizations, which were then integrated into an interactive web application built with Streamlit. 


Findings/Results:
### Publications Over Time


### Word cloud of paper titles


### Paper count by source


2. Findings Presentation

**Plot Publications Over Time**: the number of publications has shown a significant increase since 2019, with a notable surge in 2020.

**Word cloud of paper titles**: the image provides a quick, visual summary of the collective focus of the publications.

**Plot Distribution of Papers by Source**: the top publication sources is `WHO`, which account for the majority of the papers in the dataset.


For Data Cleaning and ananlysis check the `main_analysis.ipynb` file
For the Interactive Application check `app.py` file


### Getting Started

1. Clone the Repository
First, clone the project from its repository to your local machine using Git.
git clone https://github.com/charlemanxD/PLP-Python-Week8.git
cd PLP-Python-Week8

2. Set up the Environment
It's highly recommended to use a virtual environment to manage dependencies.

#### Create a virtual environment
python -m venv venv

#### Activate the virtual environment
#### On Windows:
venv\Scripts\activate
#### On macOS/Linux:
source venv/bin/activate

3. Install Dependencies
Install all the required libraries using the requirements.txt file.

`pip install -r requirements.txt`

4. Run the Streamlit Application
Finally, run the Streamlit app from your terminal. Replace `app.py` with the name of your main Streamlit file.


[dataset source](https://www.kaggle.com/datasets/allen-institute-for-ai/CORD-19-research-challenge)

I made used of the `metadat.csv`
