AI = input("Enter the AI you would like to use: (enter only groq or hf [default is groq])")
if "hf" in AI:
    from hf import generate_response
else:
    from groq import generate_response

vague = input("Enter a vague prompt. (eg. What is a car?)")
print(f"Vague Prompt Response: \n{generate_response(vague, temperature=0.5)}")

refined = input("Now refine your prompt by adding more detail(eg. How does an electric car work?)")
print(f"Refined Prompt Response: \n{generate_response(refined, temperature=0.5)}")

context = input("Now add context to your prompt (eg.Based on recent technological advancements, how does an electric car work?)")
print(f"Contextual Prompt Response: \n{generate_response(context, temperature=0.5)}")

print("How did the AI's response change when the prompt was made more specific?")
print("How did the AI's response imprve with added context?")
print("Which prompt produced the most relevant and tailored response. Why?")