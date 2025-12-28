"""
Simple test script to verify the microservice works locally
"""
import requests
import sys

BASE_URL = "http://localhost:8000"

def test_health():
    """Test health check endpoint"""
    print("Testing health check...")
    response = requests.get(f"{BASE_URL}/health")
    assert response.status_code == 200
    print("✅ Health check passed")

def test_follower_count(username="natgeo"):
    """Test follower count endpoint"""
    print(f"\nTesting follower count for @{username}...")
    response = requests.get(f"{BASE_URL}/followers/{username}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Success!")
        print(f"   Username: {data['username']}")
        print(f"   Followers: {data['follower_count']:,}")
        print(f"   Following: {data.get('following_count', 'N/A')}")
        print(f"   Posts: {data.get('post_count', 'N/A')}")
        print(f"   Verified: {data.get('is_verified', 'N/A')}")
    else:
        print(f"❌ Failed with status {response.status_code}")
        print(f"   Error: {response.text}")
        sys.exit(1)

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        username = sys.argv[1]
    else:
        username = "natgeo"
    
    try:
        test_health()
        test_follower_count(username)
        print("\n✅ All tests passed!")
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to server. Make sure the server is running:")
        print("   python app.py")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

