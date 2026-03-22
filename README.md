# 🚀 Deploy Notes App to Railway (Free)

Railway is the easiest way to get your app live with a public URL in under 2 minutes.

---

## 📋 Prerequisites

- A [GitHub](https://github.com) account (free)
- A [Railway](https://railway.app) account (free — sign in with GitHub)

---

## 🛠 Step-by-Step Deployment

### Step 1 — Push your code to GitHub

```bash
# Inside the notes-app-railway folder:
git init
git add .
git commit -m "Initial commit — Notes App"

# Create a new repo on github.com, then:
git remote add origin https://github.com/YOUR_USERNAME/notes-app.git
git push -u origin main
```

### Step 2 — Deploy on Railway

1. Go to **https://railway.app** and sign in with GitHub
2. Click **"New Project"**
3. Choose **"Deploy from GitHub repo"**
4. Select your **notes-app** repository
5. Railway auto-detects Python and starts building ✅

### Step 3 — Get your public URL

1. Click your project → **"Settings"** tab
2. Under **Domains**, click **"Generate Domain"**
3. You'll get a URL like: `https://notes-app-production-xxxx.up.railway.app`

Share this URL with anyone in the world! 🌍

---

## ⚠️ Important: Data Persistence

Railway's free tier has an **ephemeral filesystem** — notes stored in `notes.json`
will reset on redeploy.

### Fix: Use a Railway Volume (recommended)

1. Railway Dashboard → your service → **"Volumes"** tab
2. Click **"Add Volume"** → Mount path: `/data`
3. Go to **"Variables"** tab → Add: `NOTES_DIR` = `/data`

Your notes will now persist across deploys! ✅

---

## 🔧 Environment Variables (Railway Dashboard)

| Variable    | Value   | Purpose                         |
|-------------|---------|----------------------------------|
| `NOTES_DIR` | `/data` | Where notes.json is saved        |
| `PORT`      | auto    | Railway sets this automatically  |

---

## 💰 Railway Free Tier Limits

| Resource   | Free Tier                     |
|------------|-------------------------------|
| RAM        | 512 MB                        |
| Bandwidth  | 100 GB/month                  |
| Sleep      | After 30 days inactivity      |
| Domain     | Free `.up.railway.app` domain |

---

## 🔄 Redeploying Updates

Any `git push` auto-triggers a redeploy:

```bash
git add .
git commit -m "Update"
git push
```

Railway rebuilds in ~60 seconds. Zero downtime! ✅

---

## 🌐 Live API Docs

Visit: `https://your-railway-url.up.railway.app/docs`

---

## 🆚 Alternatives

| Platform   | Free Tier | Notes                         |
|------------|-----------|-------------------------------|
| **Render** | ✅ Yes    | Sleeps after 15min inactivity |
| **Fly.io** | ✅ Yes    | More control, CLI-based       |
| **Heroku** | ❌ Paid   | No longer has a free tier     |
