from imagekitio import ImageKit
from dotenv import load_dotenv
import os

# Load environment variables from a .env file into the system's environment.
# This prevents hardcoding sensitive keys directly in your code.
load_dotenv()

# Initialize the ImageKit client using the v5.x SDK syntax.
# In v5.x and newer, the backend SDK only requires the private_key for initialization.
# public_key and url_endpoint are no longer passed here, as they are primarily 
# for frontend clients or specific URL generation methods.
imageKit = ImageKit(
    private_key=os.getenv("IMAGEKIT_PRIVATE_KEY"),
)