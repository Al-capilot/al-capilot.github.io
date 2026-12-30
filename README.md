# al-capilot.github.io

Root GitHub Pages site for Al-capilot and Al-business.

## Deploy
GitHub Pages is configured to serve from the `main` branch and `/root` directory.

## API integration
The Ask AI tutor sends questions to:
`https://al-business-multi-agent.onrender.com/api/chat`

The Gemini key must be configured on the backend as a server-side environment secret. Do not put an API key in this repository. The tutor uses Gemini web grounding to prioritize open textbook and official education sources and displays available links; it is not a complete indexed textbook library and does not verify every license. Students should not submit personal or sensitive information; AI responses may be incorrect.
