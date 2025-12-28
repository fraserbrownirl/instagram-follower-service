"""
Instagram Follower Count Microservice
Fetches follower count for a given Instagram username using instaloader
"""
import os
import logging
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import instaloader

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Instagram Follower Count API",
    description="Microservice to fetch Instagram user follower counts",
    version="1.0.0"
)

# Enable CORS for edge function calls
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize instaloader
loader = instaloader.Instaloader(
    download_videos=False,
    download_video_thumbnails=False,
    download_geotags=False,
    download_comments=False,
    save_metadata=False,
    compress_json=False,
    max_connection_attempts=3
)


class FollowerCountResponse(BaseModel):
    username: str
    follower_count: int


class ErrorResponse(BaseModel):
    error: str
    message: str


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "Instagram Follower Count API",
        "version": "1.0.0"
    }


@app.get("/health")
async def health():
    """Health check endpoint"""
    return {"status": "healthy"}


@app.get("/followers/{username}", response_model=FollowerCountResponse)
async def get_follower_count(username: str):
    """
    Get follower count for an Instagram username
    
    Args:
        username: Instagram username (without @)
    
    Returns:
        FollowerCountResponse with follower count only
    """
    try:
        # Remove @ if present
        username = username.lstrip('@')
        
        if not username:
            raise HTTPException(status_code=400, detail="Username cannot be empty")
        
        logger.info(f"Fetching profile for username: {username}")
        
        # Get profile
        profile = instaloader.Profile.from_username(loader.context, username)
        
        # Extract follower count
        follower_count = profile.followers
        
        logger.info(f"Successfully fetched follower count for {username}: {follower_count} followers")
        
        return FollowerCountResponse(
            username=username,
            follower_count=follower_count
        )
        
    except instaloader.exceptions.ProfileNotExistsException:
        logger.error(f"Profile not found: {username}")
        raise HTTPException(
            status_code=404,
            detail=f"Instagram profile '{username}' not found"
        )
    except instaloader.exceptions.LoginRequiredException:
        logger.error(f"Private profile requires login: {username}")
        raise HTTPException(
            status_code=403,
            detail=f"Profile '{username}' is private. This service only supports public profiles."
        )
    except instaloader.exceptions.ConnectionException as e:
        logger.error(f"Connection error: {e}")
        raise HTTPException(
            status_code=503,
            detail="Unable to connect to Instagram. Please try again later."
        )
    except Exception as e:
        logger.error(f"Unexpected error: {e}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"An error occurred while fetching follower count: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)

