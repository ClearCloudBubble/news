import streamlit as st
import requests

# News API endpoint
NEWS_API_ENDPOINT = 'https://newsapi.org/v2/top-headlines'

# API Key accessed securely from Streamlit secrets
API_KEY = st.secrets["NEWS_API_KEY"]

# Function to fetch news
def fetch_news(country_code, category=None):
    params = {
        'country': country_code.lower(),  # Ensure lowercase country code
        'apiKey': API_KEY
    }
    if category and category.lower() != 'all':
        params['category'] = category.lower()
    response = requests.get(NEWS_API_ENDPOINT, params=params)
    return response.json()

# Streamlit UI setup
st.set_page_config(page_title='News Aggregator')
st.title('News Aggregator')
st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://images.unsplash.com/photo-1585241645927-c7a8e5840c42?ixlib=rb-4.0.3&ixid=MnwxMjA3fDB8MHxleHBsb3JlLWZlZWR8Nnx8fGVufDB8fHx8&w=1000&q=80");
        background-attachment: fixed;
        background-size: cover
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Country name to code mapping
country_map = {
    "United States": "us",
    "United Kingdom": "gb",
    "India": "in",
    "Canada": "ca",
    "Australia": "au",
    "France": "fr",
    "Germany": "de",
    "Japan": "jp",
    "China": "cn",
    "Russia": "ru",
    "Brazil": "br",
    "Mexico": "mx",
    "Italy": "it",
    "Spain": "es",
    "South Korea": "kr"
}

# Sidebar country selection
selected_country_name = st.sidebar.selectbox('Select a country', list(country_map.keys()))
selected_country_code = country_map[selected_country_name]

# Sidebar category selection
categories = ['All', 'Business', 'Entertainment', 'General', 'Health', 'Science', 'Sports', 'Technology']
selected_category = st.sidebar.selectbox('Select a category (optional)', categories)

# Fetch and display news
news = fetch_news(selected_country_code, category=selected_category)

if news.get("status") == "ok":
    articles = news.get('articles', [])
    if not articles:
        st.warning("No articles found for the selected filters.")
    for article in articles:
        st.write('###', article.get('title', 'No title'))
        st.write(article.get('url', 'No URL'))
else:
    st.error("Failed to fetch news. Please check your API key or try again later.")
