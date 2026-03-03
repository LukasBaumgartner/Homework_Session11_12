import requests

def download_book(url):
    """
    Download a Frankenstein from a given URL
    :param url: The URL to download
    :return: None
    """
    response = requests.get(url)
    print(response.status_code)
    with open("Frankenstein.txt", "w", encoding="utf-8") as file:
        file.write(response.text)

download_book("https://www.gutenberg.org/cache/epub/84/pg84.txt")


def count_unique_words(filename):
    """
    Input: filename (string)
    This function counts the number of unique words in a text file.
    :return: number of unique words
    """

    unique_words = []
    punctuation = ",.?!:;\\()-[]"

    with open(filename, "r", encoding="utf-8") as f:
        for line in f:

            # Not capital
            line = line.lower()

            for p in punctuation:
                line = line.replace(p, "")

            # Seperate
            words = line.split()

            # uniqueness
            for word in words:
                if word not in unique_words:
                    unique_words.append(word)

    return len(unique_words)


def download_book(url):
    """
    Download a William Shakespeare from a given URL
    :param url: The URL to download
    :return: None
    """
    response = requests.get(url)
    print(response.status_code)
    with open("Shakespeare:Romeo_and_Juliet.txt", "w", encoding="utf-8") as file:
        file.write(response.text)

download_book("https://www.gutenberg.org/cache/epub/1513/pg1513.txt")


def count_unique_words(filename):
    """
    Input: filename (string)
    This function counts the number of unique words in a text file.
    :return: number of unique words
    """

    unique_words = []
    punctuation = ",.?!:;\\()-[]"

    with open(filename, "r", encoding="utf-8") as f:
        for line in f:

            # Not capital
            line = line.lower()

            for p in punctuation:
                line = line.replace(p, "")

            # Seperate
            words = line.split()

            # uniqueness
            for word in words:
                if word not in unique_words:
                    unique_words.append(word)

    return len(unique_words)


print("Unique words in Frankenstein:", count_unique_words("Frankenstein.txt"))
print("Unique words in Romeo and Juliet:", count_unique_words("Shakespeare:Romeo_and_Juliet.txt"))

# Unique words in Frankenstein: 7984
# Unique words in Romeo and Juliet: 4412
# More unique words in Frankenstein than Romeo and Juliet