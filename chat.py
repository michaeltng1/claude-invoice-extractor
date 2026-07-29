import anthropic  # the official Anthropic SDK — how Python talks to the Claude API
import dotenv  # reads key=value lines out of a .env file

# Copy .env into this process's environment variables.
# override=True means a value in .env BEATS one already set in your shell.
# Keep this until the stale shell key is confirmed gone.
dotenv.load_dotenv(override=True)

# Build the API client. With no api_key= argument, it looks up
# ANTHROPIC_API_KEY in the environment — which load_dotenv() just filled in.
client = anthropic.Anthropic()

# Send one message and wait for the complete reply.
messages = []
convo_started = False
total_input_token_cost = 0
total_output_token_cost = 0

while True:
    claude_input = input("Type your Input to Claude:")
    if claude_input.lower() in ["quit", "exit"]:
        break
    convo_started = True
    messages.append({"role": "user", "content": claude_input})
    response = client.messages.create(
        model="claude-opus-4-8",  # which Claude model answers
        max_tokens=1024,  # ceiling on reply length; hitting it cuts the reply off
        messages=messages
    )
    messages.append({"role": "assistant", "content": response.content})

    # response.content is a LIST of blocks, not a plain string.
    # With search on you also get search-machinery blocks, which have no .text —
    # so check the type and print only the words Claude wrote.
    for block in response.content:
        if block.type == "text":
            print(block.text)

    input_token_cost = response.usage.input_tokens /1_000_000 * 5
    output_token_cost = response.usage.output_tokens /1_000_000 * 25
    total_input_token_cost += input_token_cost
    total_output_token_cost += output_token_cost

    print ()
    print ("-" * 40)
    print ()

    print(f"""
        Cost Input Tokens = ${input_token_cost:>10.6f} 
        Cost Output Tokens = ${output_token_cost:>10.6f}
        """)

print ()
print("-" * 40)
print ()

if convo_started:
    print(f"""
        Cost Input Tokens = ${total_input_token_cost:>10.6f} 
        Cost Output Tokens = ${total_output_token_cost:>10.6f} 
        Total Cost = ${total_input_token_cost + total_output_token_cost:>10.6f}
        """)
else:
    print("No conversation was started, so no cost was incurred.")
