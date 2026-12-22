
from google import genai
from concurrent.futures import ThreadPoolExecutor

# Initialize Gemini client
client = genai.Client(api_key="")

MODEL = "gemini-3.5-flash-lite"


# Agent 1: Movie Rating Agent
def review_agent(movie):

    prompt = f"""
    Analyse the movie: {movie}

    Give only the overall movie rating out of 10.

    Format:
    Rating: X/10

    Do not provide any additional explanation.
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text


# Agent 2: Storyline Agent
def story_agent(movie):

    prompt = f"""
    Analyse the movie: {movie}

    Provide a very brief storyline in maximum 2-3 sentences.

    Do not reveal major spoilers.
    Do not provide additional explanations.
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text


# Agent 3: Character Agent
def character_agent(movie):

    prompt = f"""
    Analyse the movie: {movie}

    List only the main characters and the actors
    who played them.

    Format:
    1. Character Name - Actor Name
    2. Character Name - Actor Name

    Do not provide character descriptions.
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text


# Get movie name from user
movie = input("Enter movie name: ")


# PARALLEL EXECUTION
with ThreadPoolExecutor(max_workers=3) as executor:

    # Submit all three agents simultaneously
    rating_future = executor.submit(review_agent, movie)

    story_future = executor.submit(story_agent, movie)

    character_future = executor.submit(character_agent, movie)

    # Collect results
    rating = rating_future.result()

    storyline = story_future.result()

    characters = character_future.result()


# Display final results
print("\n========== MOVIE RATING ==========")
print(rating)

print("\n========== STORYLINE ==========")
print(storyline)

print("\n========== MAIN CHARACTERS ==========")
print(characters)
