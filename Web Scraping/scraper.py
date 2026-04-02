import requests
from bs4 import BeautifulSoup
import matplotlib.pyplot as plt


def main():
    url = "https://news.ycombinator.com/item?id=42919502"
    response = requests.get(url)
    print(f"Scraping: {url}")

    soup = BeautifulSoup(response.content, "html.parser")

    # Find all elements with class="ind" and indent level = 0
    elements = soup.find_all(class_="ind", indent=0)

    # For each of these elements, find the next element with class="comment"
    comments = [e.find_next(class_="comment") for e in elements]
    print(f"Comments: {len(comments)}")

    # Map of technology keywords to search for
    # and the occurrence count initialized at 0
    keywords = {
        "python": 0,
        "javascript": 0,
        "typescript": 0,
        "go": 0,
        "c#": 0,
        "java": 0,
        "rust": 0
    }

    # Show each comment (job post)
    for comment in comments:
        # Get the comment text and lowercase it
        comment_text = comment.get_text().lower()

        # Split comment by space which creates an array of words,
        # strip punctuation and use a set to keep only unique words
        words = {w.strip(".,/:;!@") for w in comment_text.split(" ")}

        # Search for each keyword in the unique words set
        for k in keywords:
            if k in words:
                keywords[k] += 1

    print(keywords)

    # Plot a bar graph
    plt.bar(keywords.keys(), keywords.values())
    plt.xlabel("Language")
    plt.ylabel("# of Mentions")
    plt.title("Programming Language Mentions in HN Who's Hiring")
    plt.show()


if __name__ == "__main__":
    main()
