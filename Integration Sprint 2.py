
# TV Show and Movie Rating System
def show_details(title, category, genre, platform, rating):
    print()
    print("Your selection")
    print("Title:", title)
    print("Category:", category)
    print("Genre:", genre)
    print("Platform:", platform)
    print("Rating:", rating, "/ 10")

#Function to explain user's rating
def show_rating(rating):
    if rating >= 9:
        print("You really liked this one!")
    elif rating >= 7:
        print("You liked this one!")
    elif rating >= 5:
        print("You barely like this one.")
    else:
        print("This one was not your favorite")

#Function that checks the movie or TV show selection
def check_selection(category, genre, rating):
    if rating >= 9 and genre.lower() == "horror":
        print("You like horror movies!")
    if category.lower() == "movie" or category.lower() == "film":
        print("You selected a movie!")
    if not (rating < 7):
        print("You gave this a good rating!")

print("Welcome to my TV Show and Movie Rating System!")
print("-------------------------------------------")

#Asks for user's name
name = input("What is your name? ")

#Keeps count
ratings_total = 0
items_rated = 0
favorites = 0

#Allows the user to rate three TV shows or movies
for number in range (1,4):
    print("Entry number:", number)
    title = input("Enter the movie or TV show title: ")
    category = input("Is it a movie or TV show? ")
    genre = input("Enter the genre: ")
    platform = input("Enter the streaming platform: ")

    #Ask for rating and watch times
    rating = float(input("Rate it from 1 to 10: "))
    while rating < 1 or rating > 10:
        print("Invalid rating! Please enter a number between 1 and 10.")
        rating = float(input("Rate it from 1 to 10: "))
    watch_minutes = int(input("Enter watch time in minutes: "))

    #Display the information
    print()
    print("Hello,", name)
    show_details(title, category, genre, platform, rating)
    show_rating(rating)
    check_selection(category, genre, rating)

    if genre.lower() != "horror":
        print("You selected another genre other than horror!")

    #Add the current rating to the total
    ratings_total += rating

    #count this movie or TV show
    items_rated += 1

    #Count highly rated titles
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
    print("Watch time:", full_hours, "hours and", leftover_minutes, "minutes")
    print("Decimal hours:", decimal_hours)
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

#Display the final summary
print()
print("Your rating summary")
print("Total titles rated:", items_rated)

if items_rated > 0:
    average_rating = ratings_total / items_rated
    print("Average rating:", round(average_rating, 2))
print("Titles rated 9 or higher:", favorites)

print("Thank you for using my rating system!")
