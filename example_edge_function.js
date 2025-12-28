/**
 * Example Edge Function (Vercel/Cloudflare Workers/etc.)
 * 
 * Replace YOUR_SERVICE_URL with your deployed microservice URL
 * Examples:
 * - Railway: https://your-app.railway.app
 * - Render: https://your-app.onrender.com
 * - Fly.io: https://your-app.fly.dev
 */

const SERVICE_URL = process.env.INSTAGRAM_SERVICE_URL || 'https://your-service.railway.app';

/**
 * Get Instagram follower count for a username
 * @param {string} username - Instagram username (without @)
 * @returns {Promise<{follower_count: number, username: string}>}
 */
export async function getInstagramFollowerCount(username) {
  // Remove @ if present
  const cleanUsername = username.replace(/^@/, '');
  
  if (!cleanUsername) {
    throw new Error('Username is required');
  }

  try {
    const response = await fetch(`${SERVICE_URL}/followers/${encodeURIComponent(cleanUsername)}`, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
      },
    });

    if (!response.ok) {
      const error = await response.json().catch(() => ({ detail: response.statusText }));
      
      if (response.status === 404) {
        throw new Error(`Instagram profile '${cleanUsername}' not found`);
      } else if (response.status === 403) {
        throw new Error(`Profile '${cleanUsername}' is private`);
      } else if (response.status === 503) {
        throw new Error('Instagram service temporarily unavailable');
      } else {
        throw new Error(error.detail || `Failed to fetch follower count: ${response.statusText}`);
      }
    }

    const data = await response.json();
    return data;
  } catch (error) {
    // Re-throw if it's already a proper error
    if (error instanceof Error) {
      throw error;
    }
    throw new Error(`Network error: ${error.message}`);
  }
}

/**
 * Example usage in a signup handler
 */
export async function handleSignup(request) {
  const { instagramHandle } = await request.json();
  
  try {
    // Fetch follower count
    const profile = await getInstagramFollowerCount(instagramHandle);
    
    // Use the follower count in your signup logic
    console.log(`User ${instagramHandle} has ${profile.follower_count} followers`);
    
    // Save to database, etc.
    return new Response(JSON.stringify({
      success: true,
      instagramHandle,
      followerCount: profile.follower_count,
    }), {
      status: 200,
      headers: { 'Content-Type': 'application/json' },
    });
  } catch (error) {
    return new Response(JSON.stringify({
      success: false,
      error: error.message,
    }), {
      status: 400,
      headers: { 'Content-Type': 'application/json' },
    });
  }
}

// Example for Vercel Edge Function
export const config = {
  runtime: 'edge',
};

// Example for Cloudflare Workers
export default {
  async fetch(request) {
    if (request.method === 'POST') {
      return handleSignup(request);
    }
    return new Response('Method not allowed', { status: 405 });
  },
};

