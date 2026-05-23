const API_BASE_URL = 'http://127.0.0.1:8000';

export const generateSite = async (prompt) => {
  try {
    const response = await fetch(`${API_BASE_URL}/api/generate-site`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ prompt }),
    });

    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || 'Failed to generate site');
    }

    return await response.json();
  } catch (error) {
    console.error('API Error:', error);
    throw error;
  }
};
