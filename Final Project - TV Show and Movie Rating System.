"""TV Show and Movie Rating System

This program allows the users to rate movies and TV shows,
calculate their watch times,
and view a summary of their ratings"""

try:
    from tabulate import tabulate
except ImportError:
    print("The tabulate library is required.")
    print("Please install it by using: pip install tabulate")
    raise SystemExit(1)

import math

__author__ = "Nahia Gonzalez"


def show_details(title, category, genre, platform, rating):
    """Display details about a movie or TV show"""
    print()
    print("Your selection")
    print("Title:", title)
    print("Category:", category)
    print("Genre:", genre)
    print("Platform:", platform)
    print("Rating:", rating, "/ 10")


# Function to explain user's rating
def show_rating(rating):
    """Display a message based on the4 rating """
    if rating >= 9:
        print("You really liked this one!")
    elif rating >= 7:
        print("You liked this one!")
    elif rating >= 5:
        print("You barely like this one.")
    else:
        print("This one was not your favorite")


def check_selection(category, genre):
    """Check the category and genre of a selection."""

    # Check if user selected a movie or TV show
    if category.lower() == "movie":
        print("You selected a movie!")
    elif category.lower() == "film":
        print("You selected a film!")
    elif category.lower() == "tv show":
        print("You selected a TV show!")
    else:
        print("You selected another category!")

    # Check genre
    if genre.lower() == "horror":
        print("You selected a horror movie or TV show!")
    elif genre.lower() == "comedy":
        print("You selected a comedy movie or TV show!")
    elif genre.lower() == "romance":
        print("You selected a romance movie or TV show!")
    elif genre.lower() == "drama":
        print("You selected a drama movie or TV show!")
    elif genre.lower() in ("scifi", "sci-fi", "sci fi"):
        print("You selected a science fiction movie or TV show!")
    elif genre.lower() == "action":
        print("You selected an action movie or TV show!")
    else:
        print("You selected another genre!")


def display_summary_table(rated_titles):
    """Display a summary of the ratings table"""
    table_data = []

    for movie in rated_titles:
        table_data.append([
            movie["title"],
            movie["category"],
            movie["genre"],
            movie["platform"],
            movie["rating"]
        ])
    headers = ["Title", "Category", "Genre", "Platform", "Rating"]

    print()
    print("FINAL MOVIE AND TV SHOW SUMMARY")
    print(tabulate(table_data, headers=headers, tablefmt="grid"))


def main():
    """Run the TV show and Movie Rating System."""
    print("Welcome to my TV Show and Movie Rating System!")
    print("-------------------------------------------")

    # Asks for user's name
    name = input("What is your name? ")

    # Keeps count
    ratings_total = 0
    items_rated = 0
    favorites = 0
    # Store information about each movie or TV show
    rated_titles = []

    # Allows the user to rate three TV shows or movies
    for number in range(1, 4):
        print("Entry number:", number)
        title = input("Enter the movie or TV show title: ")
        category = input("Is it a movie or TV show? ")
        genre = input("Enter the genre: ")
        platform = input("Enter the streaming platform: ")

        # Ask for rating and watch times
        rating = 0

        while not (1 <= rating <= 10):
            try:
                rating = float(input("Rate it from 1 to 10: "))

                if not math.isfinite(rating):
                    print("Please enter a valid number.")
                    rating = 0
                elif not (1 <= rating <= 10):
                    print("Enter a rating between 1 and 10.")
            except ValueError:
                print("Invalid input! Enter a number between 1 and 10.")

        # Ask for a valid watch time
        watch_minutes = -1

        while watch_minutes < 0:
            try:
                watch_minutes = int(input("Watch minutes: "))
                if watch_minutes < 0:
                    print("Watch time cannot be negative!")
            except ValueError:
                print("Invalid input! Please enter whole minutes.")

        # Display the information
        print()
        print("Hello,", name)
        show_details(title, category, genre, platform, rating)
        show_rating(rating)
        check_selection(category, genre)

        # Add the current rating to the total
        ratings_total += rating

        # count this movie or TV show
        items_rated += 1

        # Store the current movie or TV show information
        movie_info = {
            "title": title,
            "category": category,
            "genre": genre,
            "platform": platform,
            "rating": rating
        }

        rated_titles.append(movie_info)

        # Count highly rated titles
        if rating >= 9:
            favorites += 1

        # Calculate the watch time
        full_hours = watch_minutes // 60
        leftover_minutes = watch_minutes % 60
        decimal_hours = watch_minutes / 60

        # Calculate additional information
        points_from_perfect = 10 - rating
        rating_plus_one = rating + 1
        double_watch_time = watch_minutes * 2
        rating_squared = rating ** 2

        # Display the calculations
        print()
        print("Watch Time Information:")
        print("Watch time:", full_hours, "hours and",
              leftover_minutes, "minutes")
        print("Decimal hours:", round(decimal_hours, 2))
        print("Double watch time:", double_watch_time)

        # Display rating calculations
        print()
        print("Rating Information:")
        print("Points away from a perfect 10:", points_from_perfect)
        print("Rating plus one:", rating_plus_one)
        print("Rating squared:", rating_squared)

        # Practice using sep and end
        print()
        print(title, genre, platform, sep=" | ")
        print("Final rating: ", end="")
        print(rating, "/ 10")


    # Display the final summary
    print()
    print("Your rating summary")

    display_summary_table(rated_titles)

    print("Total titles rated:", items_rated)

    if items_rated > 0:
        average_rating = ratings_total / items_rated
        print("Average rating:", round(average_rating, 2))

    print("Titles rated 9 or higher:", favorites)
    print("Thank you for using my rating system!")



if __name__ == "__main__":
    main()
