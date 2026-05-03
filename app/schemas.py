from pydantic import BaseModel

# Pydantic schema used for data validation.
# Note: This is currently unused in the upload endpoint, 
# but is typically used to validate incoming JSON request bodies 
# for standard (non-file) POST requests.
class PostCreate(BaseModel):
    title: str
    content: str