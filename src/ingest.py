import warnings
from bs4 import GuessedAtParserWarning
warnings.filterwarnings('ignore', category=GuessedAtParserWarning)
import wikipedia
import os

# Directory creation
DATA_DIR = 'data'
if os.path.exists(DATA_DIR) and not os.path.isdir(DATA_DIR):
    os.remove(DATA_DIR)
if not os.path.isdir(DATA_DIR):
    os.makedirs(DATA_DIR)

# Updated list of article titles
titles = [
    "Convolutional neural network",
    "Recurrent neural network",
    "Long short-term memory",
    "Transformer (machine learning model)",
    "Gradient descent",
    "K-means clustering",
    "Principal component analysis",
    "Bayesian inference",
    "Markov chain",
    "Hidden Markov model"
]

# Fetch summaries and save to text files
for title in titles:
    try:
        summary = wikipedia.summary(title, sentences=5)
    except wikipedia.exceptions.DisambiguationError as e:
        print(f"DisambiguationError for '{title}': options={e.options}. Skipping.")
        continue
    except wikipedia.exceptions.PageError:
        print(f"PageError: '{title}' not found. Skipping.")
        continue
    except Exception as e:
        print(f"Error fetching '{title}': {e}. Skipping.")
        continue

    # Safe filename generation
    filename = title.lower().replace(' ', '_')
    filename = filename.replace('(', '').replace(')', '').replace('-', '_')
    filename = f"{filename}.txt"
    path = os.path.join(DATA_DIR, filename)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(summary)
    print(f"Saved summary for '{title}' to {path}")