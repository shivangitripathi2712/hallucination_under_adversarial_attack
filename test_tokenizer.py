import os
from transformers import AutoTokenizer

# Ensure the token is set in the environment
token = os.getenv('HUGGINGFACE_HUB_TOKEN')

if token is None:
    raise ValueError("HUGGINGFACE_HUB_TOKEN environment variable is not set.")

print("Hugging Face token found.")

# Replace 'meta-llama/Llama-2-7b-chat-hf' with your model path
tokenizer = AutoTokenizer.from_pretrained('meta-llama/Llama-2-7b-chat-hf', trust_remote_code=True, token=token)
print("Tokenizer loaded successfully.")

