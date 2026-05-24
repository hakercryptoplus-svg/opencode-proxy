# OpenAI-Compatible Proxy for OpenCode

This repository contains a simple Flask-based proxy server that allows you to use OpenCode (or any OpenAI-compatible application) with a custom API endpoint. This is particularly useful if you want to route your requests through a specific service or modify them before reaching the final AI model.

## Features

*   **OpenAI API Compatibility:** Exposes an endpoint (`/v1/chat/completions`) that mimics the OpenAI chat completions API.
*   **Model Mapping:** Automatically maps the requested model (e.g., `openai/gpt-4o`) to a predefined target model (e.g., `claude-opus-4-7`).
*   **Environment Variable Configuration:** Easily configure the target API base URL, API key, and default model mapping using environment variables.
*   **Deployment Ready:** Includes `requirements.txt` and `Dockerfile` for easy deployment to platforms like Vercel, Replit, or any Docker-compatible environment.

## How it Works

The proxy server intercepts requests sent to its `/v1/chat/completions` endpoint. It then modifies the `model` field in the request payload to a predefined model and forwards the request to the `TARGET_API_BASE_URL` using the `TARGET_API_KEY`.

## Setup and Deployment

### 1. Clone the Repository

```bash
git clone [YOUR_REPOSITORY_URL]
cd openai-compatible-proxy
```

### 2. Configure Environment Variables

Before deploying, you need to set the following environment variables:

*   `TARGET_API_BASE_URL`: The base URL of the target API you want to proxy to (e.g., `https://claude-gemma-deploy--mraboodaihakerd.replit.app/api/v1`).
*   `TARGET_API_KEY`: The API key for the target API.
*   `DEFAULT_MODEL_MAPPING`: The model name you want to map all incoming requests to (e.g., `claude-opus-4-7`).
*   `PORT` (Optional): The port the Flask app will run on. Defaults to `5000`.

**Example for local development (using a `.env` file or direct export):**

```bash
export TARGET_API_BASE_URL="https://claude-gemma-deploy--mraboodaihakerd.replit.app/api/v1"
export TARGET_API_KEY="sk-cgw-ca4a05caf8847ca9190e076225f80cc7da0600959d5d52c0e561db97abe6981e"
export DEFAULT_MODEL_MAPPING="claude-opus-4-7"
```

### 3. Local Development (Optional)

To run the proxy locally:

```bash
pip install -r requirements.txt
python proxy.py
```

The server will start on `http://0.0.0.0:5000` (or the port specified by `PORT`).

### 4. Deployment to Cloud Platforms (e.g., Vercel, Replit, Render, Heroku)

Most cloud platforms support deploying Flask applications or Docker containers. You will need to:

1.  **Create a new project** on your chosen platform.
2.  **Connect your GitHub repository** to the platform.
3.  **Configure the environment variables** (`TARGET_API_BASE_URL`, `TARGET_API_KEY`, `DEFAULT_MODEL_MAPPING`) in the platform's settings.
4.  **Deploy the application.** The platform should automatically detect the `Dockerfile` or `requirements.txt` and build/run your application.

Once deployed, the platform will provide you with a public URL (e.g., `https://your-proxy-app.vercel.app`). This will be your `BASE_URL` for OpenCode.

## Using with OpenCode

After deploying your proxy, you can configure OpenCode to use it by updating your `opencode.json` file (or similar configuration) to point to your proxy's URL and use the `TARGET_API_KEY` you configured.

Example `opencode.json`:

```json
{
  "provider": {
    "openai": {
      "baseURL": "https://your-proxy-app.vercel.app/v1",
      "apiKey": "sk-cgw-ca4a05caf8847ca9190e076225f80cc7da0600959d5d52c0e561db97abe6981e" // This is your TARGET_API_KEY
    }
  },
  "model": "openai/gpt-4o" // This will be mapped to DEFAULT_MODEL_MAPPING by the proxy
}
```

**Note:** The `apiKey` in your `opencode.json` will be the `TARGET_API_KEY` you set in your proxy's environment variables. The `model` in `opencode.json` will be overridden by the `DEFAULT_MODEL_MAPPING` in the proxy.

## Contributing

Feel free to fork this repository, open issues, or submit pull requests.
