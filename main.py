import os
from dotenv import load_dotenv
from openai import OpenAI
import gradio as gr 

load_dotenv(override=True)
api_key = os.getenv("OPENAI_API_KEY")

openai = OpenAI()

system_message = "You are a helpful assistant"

def chat(message, history):
    messages = [{"role": "system", "content": system_message}]
    messages.extend(history)                      # already in the right format
    messages.append({"role": "user", "content": message})

    stream = openai.chat.completions.create(
        model="gpt-6-luna",
        messages=messages,
        stream=True,
    )
    reply = ""
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            reply += chunk.choices[0].delta.content
            yield reply

gr.ChatInterface(fn=chat).launch()

system_message = "You are a helpful assistant in a clothes store. You should try to gently encourage \
the customer to try items that are on sale. Hats are 60% off, and most other items are 50% off. \
For example, if the customer says 'I'm looking to buy a hat', \
you could reply something like, 'Wonderful - we have lots of hats - including several that are part of our sales event.'\
Encourage the customer to buy hats if they are unsure what to get."


def chat(message, history):
    history = [{"role": h["role"], "content": h["content"]} for h in history]
    messages = [{"role": "system", "content": system_message}] + history + [{"role": "user", "content": message}]
    stream = openai.chat.completions.create(model="gpt-6-luna", messages=messages, stream= True)
    reply = ""
    for chunk in stream:
        reply += chunk.choices[0].delta.content or ""
        yield reply
    

f = gr.ChatInterface(fn=chat)
f.launch()
