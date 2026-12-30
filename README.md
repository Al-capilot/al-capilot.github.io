# al-capilot.github.io

Root GitHub Pages site for Al-capilot and Al-business.

## Deploy
GitHub Pages is configured to serve from the `main` branch and `/root` directory.

On Render, the preferred option is a **Static Site** with Build Command `true` and Publish Directory `.`. If a Render **Docker Web Service** was already created instead, the repository also includes a Dockerfile that serves the same static page through nginx; redeploy that service from `main`. Do not use the backend repository for the website service.

## API integration
The Ask AI tutor sends questions to:
`https://al-business-backend.onrender.com/api/chat`

The Gemini key must be configured on the backend as a server-side environment secret. Do not put an API key in this repository. The tutor uses Gemini web grounding to prioritize open textbook and official education sources and displays available links; it is not a complete indexed textbook library and does not verify every license. Students should not submit personal or sensitive information; AI responses may be incorrect.
