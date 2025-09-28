import gradio as gr
from mind_ease_bot import mind_ease_chat
import json
import os

with open(os.path.abspath(os.path.join(os.path.dirname(__file__), 'branding.json'))) as f:
    brand_info = json.load(f)['brand']

with gr.Blocks(title=brand_info["organizationName"]) as demo:
    gr.HTML(f'''<div style="display:flex;justify-content:center;margin-bottom:20px;">
            <img src="{brand_info['logo']['title']}" alt="{brand_info['organizationName']} Logo" style="height:100px;">
            </div>''')

    gr.ChatInterface(
        fn=mind_ease_chat,
        chatbot=gr.Chatbot(height=500, avatar_images=(None, brand_info['chatbot']['avatar']), type="messages"),
        title=brand_info['organizationName'],
        description=brand_info['slogan'],
        type="messages",
        examples=[
            ["I'm feeling anxious, what can I do?"],
            ["How do I manage stress daily?"],
            ["Can you suggest some calming techniques?"],
            ["How can I improve my sleep routine?"],
            ["What are good mindfulness exercises?"]
        ]
    )

if __name__ == "__main__":
    demo.launch()
