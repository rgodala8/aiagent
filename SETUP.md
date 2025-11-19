# API Keys Setup Guide

## Quick Setup

Create a `.env` file in this directory with your API keys:

```bash
OPENAI_API_KEY=your_openai_api_key_here
ARCADE_API_KEY=your_arcade_api_key_here
VAPI_API_KEY=your_vapi_api_key_here
```

## How to Get API Keys

1. **OpenAI API Key**
   - Visit: https://platform.openai.com/api-keys
   - Sign up or log in
   - Create a new API key
   - Copy and paste into `.env`

2. **Arcade API Key** (for Gmail/Calendar/Docs integration)
   - Visit: https://arcade.chat
   - Sign up for an account
   - Get your API key from the dashboard
   - Copy and paste into `.env`

3. **Vapi API Key** (for voice calls)
   - Visit: https://vapi.ai
   - Sign up for an account
   - Get your API key from the dashboard
   - Copy and paste into `.env`

## Alternative: Use the Setup Script

Run the interactive setup script:

```bash
python3 setup_keys.py
```

This will prompt you for each API key and create the `.env` file automatically.

## Verify Setup

After creating your `.env` file, you can test the agent:

```bash
python3 agent.py
```

