# What it is
- This is a simple little pygame application that uses OpenAI Whisper speech to text to compare a user's verbal reading to the prompt on screen
- If the user reads a word correctly, it is rendered on the screen below the prompt in green to indicate the user was correct in their reciting
- If the user reads a work incorrectly, it is rendered on the screen below the prompt in red to indicate the user was incorrect in their reciting

# Where I'm at
- So far the only progress has been to compare the output of an audio file to a hardcoded prompt

# Where I'm headed
- Next goals are to setup a system to allow the user to indicate when they are ready to record. Perhaps a simple key press to begin and end recording.
- I will need to route the recorderHelper and sstHelper files to the main application file so that the user can interact with the recorder and the STT model can analyze the input

# The final goal
- Eventually, I will create combat animations and when the user is correct, their player character will render a successful attack animation
- When the user is incorrect, their enemy will render a successful attack animation.
- At the end of a round, whoever has the most remaining hit points wins the round
- Winning the round will adjust a deterministic difficult slider, which will query a new sentence from a higher reading level
- A losing round will adjust the difficulty slider to a lower reading level
- This mechanism will allow the system to scale based on the user's reading skill
- The sentences will be stored in a SQLite database and shall be created by using stocastic word generation to combine A beca style cirriculum with video game narratives
