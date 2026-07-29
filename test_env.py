import dotenv  # reads key=value lines out of a .env file
import os  # gives access to environment variables through os.environ
import anthropic  # needed for the live key check further down

# override=True so this test reads the SAME key extract.py does (the .env one).
# Without it, a leftover shell variable wins and you'd be testing the wrong key.
dotenv.load_dotenv(override=True)

try:
    api_key: str = os.environ["ANTHROPIC_API_KEY"]  # look it up; KeyError if absent
    if api_key == "":  # set-but-blank is a different failure than missing
        print("ANTHROPIC_API_KEY Load FAIL: Empty Value")
    else:
        print("ANTHROPIC_API_KEY Load SUCCESS")  # present and non-empty

        # Being present doesn't mean it works. Ask the server directly.
        # models.list() authenticates and costs zero tokens.
        try:
            anthropic.Anthropic(api_key=api_key).models.list(limit=1)
            print("ANTHROPIC_API_KEY Verify SUCCESS")  # server accepted the key
        except anthropic.AuthenticationError:
            print("ANTHROPIC_API_KEY Verify FAIL: server rejected the key")
except KeyError as err:  # the variable doesn't exist at all
    print(f"ANTHROPIC_API_KEY Load FAIL: {err}")
