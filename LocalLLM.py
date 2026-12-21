#Import library
import ollama
#Invoke local LLM
def call_llm(prompt):
    response = ollama.generate(
        model="llama3.2:1b",
        prompt=prompt
    )
    return response["response"]
user_input =input("Enter the instruction: ") #call_llm("Hello, how are you?")
print("user Input: \n",user_input)
result =call_llm(user_input)
print("*****Ai Response****")
print(result)