import os
from langchain_mistralai.chat_models import ChatMistralAI
from langchain_core.messages import SystemMessage, AIMessage, HumanMessage
from dotenv import load_dotenv


load_dotenv()



model = ChatMistralAI(
    model="mistral-small-2506",
    temperature=0.7
)



print('Press 1 for Angry mode.')
print('Press 2 for Sad mode.')
print('Press 3 for Funny mode.')

choice = int(input('Your mode: '))
if choice == 1:
     mode = "You are an angry AI agent. So, respond aggressively."
elif choice == 2:
    mode = "You are a sad AI agent. So, reply sadly and depressed"
elif choice == 3:
    mode = 'You are a Funny AI agent. So, respond with jokes and humor.'

messages = [
    SystemMessage(content=mode)
]

while True:
    prompt = input('You: ')
    messages.append(HumanMessage(content=prompt))

    if prompt == '0':
        break
    response = model.invoke(messages)
    messages.append(AIMessage(content=response.content))
    print('Bot: ', response.content)


print(messages)