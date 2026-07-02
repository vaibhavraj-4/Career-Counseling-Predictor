# Deploy Your App Online (Free)

Share your Career Counseling Predictor with a public link — no cost.

---

## Easiest: Streamlit Community Cloud

1. **Put your code on GitHub** (a free account at https://github.com):
   - Create a new repository.
   - Upload every file EXCEPT `.env` (it's already blocked by `.gitignore` — keep it that way).
2. Go to **https://share.streamlit.io** and sign in with GitHub.
3. Click **"New app"**, pick your repository, and set the main file to `app.py`.
4. Under **Advanced settings → Secrets**, paste your key like this:
   ```
   GEMINI_API_KEY = "your_key_here"
   ```
   (On the cloud there is no `.env` file, so the app reads the key from Secrets.
   The code already checks the environment, and Streamlit exposes secrets there.)
5. Click **Deploy**. In ~2 minutes you get a public link like
   `https://your-app.streamlit.app`.

---

## Alternative: Hugging Face Spaces

1. Create a free account at https://huggingface.co.
2. Click **New → Space**, choose **Streamlit** as the SDK.
3. Upload your files (again, NOT `.env`).
4. In **Settings → Variables and secrets**, add `GEMINI_API_KEY`.
5. The Space builds automatically and gives you a public link.

---

## Important reminders

- **Never upload your `.env` file or paste your key into public code.**
- The Gemini free tier has request limits — fine for demos and personal use.
- If the app says "No API key found" online, you forgot to add the secret.

Done — your project is now live for anyone to use. 🌍
