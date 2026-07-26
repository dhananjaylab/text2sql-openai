import os
from typing import List
import tiktoken
from .logging import log
from jinja2 import Template
from openai import OpenAI as Client

class OAI:
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY environment variable is not set")
        self.client = Client(api_key=api_key)

class OAIEmbedding(OAI):
    def generate(self, text: str) -> List[float]:
        return self.client.embeddings.create(
            input=text, model="text-embedding-3-small",
        ).data[0].embedding
    
def count_token(text: str) -> int:
    encoding = tiktoken.get_encoding("cl100k_base")
    return len(encoding.encode(text))

class OAIChat(OAI):
    def generate(self, messages: list, **kwargs) -> List[float]:
        # chat api may return message with no content.
        message = self.client.chat.completions.create(
            model="gpt-3.5-turbo-1106",
            messages=messages,
            **kwargs,
        ).choices[0].message
        return getattr(message, "content", "")

    def stream(self, messages: list, **kwargs):
        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo-1106",
            messages=messages,
            stream=True,
            **kwargs,
        )

        for chunk in response:
            if not chunk.choices:
                continue
            if chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content
            else:
                yield ""

def render_with_token_limit(template: Template, token_limit: int, **kwargs) -> str:
    text = template.render(**kwargs)
    token_count = count_token(text)
    if token_count > token_limit:
        message = f"token count {token_count} exceeds limit {token_limit}"
        log(message)
        raise ValueError(message)
    return text




if __name__ == "__main__":
    print(count_token("hello world, this is impressive"))