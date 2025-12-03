import requests

def get_movie_info(title, api_key):
    url = f"http://www.omdbapi.com/?t={title}&apikey={api_key}"
    try:
        response = requests.get(url)
        return response.json()
    except requests.exceptions.ConnectionError:
        return {"Response": "False", "Error": "No Internet Connection"}

def main():
    api_key = "8fe23aa6"

    while True:
        movie_title = input("\nEnter a movie title (or 'exit' to quit): ").strip()
        if movie_title.lower() == "exit":
            print("Goodbye!")
            break
        
        data = get_movie_info(movie_title, api_key)

        if data["Response"] == "True":
            print("\n🎬 Movie Found:")
            print(f"Title : {data['Title']}")
            print(f"Year  : {data['Year']}")
            print(f"Genre : {data['Genre']}")
            print(f"Rating: {data['imdbRating']}")
            print(f"Cast  : {data['Actors']}")
            print(f"Plot  : {data['Plot']}")
        else:
            print(f"❌ {data.get('Error', 'Movie not found. Try a different title.')}")

if __name__ == "__main__":
    main()
