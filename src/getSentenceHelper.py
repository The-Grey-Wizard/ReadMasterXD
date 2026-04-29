"""
- This Helper is to generate a sentence for the game round
- The plan is to setup a SQLite database with A Beka style sentences with video game influences (e.g. Sonic)
- The database will contain different grade levels of reading
- The game will adaptively query random sentences at higher or lower levels to adjust difficulty to user's current reading level
"""



def get_sentence():
    sentence = "The quick brown fox jumped over the lazy dog" #TODO Replace this hardcoded string with SQL query
    list_of_words = []
    for word in sentence.split():
        list_of_words.append(word)

    return list_of_words