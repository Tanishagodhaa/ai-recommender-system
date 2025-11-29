# 📤 How to Upload to GitHub

## Prerequisites

1. **Install Git** (if not already installed)
   - Download from: https://git-scm.com/downloads
   - Verify: `git --version`

2. **GitHub Account**
   - Create at: https://github.com/signup

## 🚀 Upload Steps

### Option 1: Using GitHub Desktop (Easiest)

1. **Download GitHub Desktop**
   - https://desktop.github.com/

2. **Sign in to GitHub Desktop**
   - File → Options → Sign in

3. **Add Repository**
   - File → Add Local Repository
   - Choose folder: `C:\Aap2`

4. **Publish Repository**
   - Click "Publish repository" button
   - Set name: `ai-recommender-system`
   - Add description: "AI-powered book and movie recommender with Streamlit UI"
   - Choose public or private
   - Click "Publish Repository"

5. **Done!** Your project is now on GitHub

---

### Option 2: Using Command Line

Open PowerShell in `C:\Aap2` and run these commands:

#### Step 1: Initialize Git Repository
```bash
git init
```

#### Step 2: Add All Files
```bash
git add .
```

#### Step 3: Create First Commit
```bash
git commit -m "Initial commit: AI-powered book/movie recommender with Streamlit UI"
```

#### Step 4: Create GitHub Repository
1. Go to https://github.com/new
2. Repository name: `ai-recommender-system`
3. Description: "AI-powered book and movie recommender with Streamlit UI"
4. Choose Public or Private
5. **DO NOT** initialize with README (we already have one)
6. Click "Create repository"

#### Step 5: Link and Push
Replace `YOUR_USERNAME` with your GitHub username:

```bash
git remote add origin https://github.com/YOUR_USERNAME/ai-recommender-system.git
git branch -M main
git push -u origin main
```

**Enter your GitHub credentials when prompted**

---

### Option 3: Using VS Code

1. **Open folder in VS Code**
   - File → Open Folder → Select `C:\Aap2`

2. **Initialize Repository**
   - Click Source Control icon (left sidebar)
   - Click "Initialize Repository"

3. **Stage Changes**
   - Click "+" next to Changes to stage all files

4. **Commit**
   - Enter message: "Initial commit: AI-powered recommender"
   - Click ✓ (checkmark) to commit

5. **Publish to GitHub**
   - Click "Publish to GitHub" button
   - Choose repository name: `ai-recommender-system`
   - Select public/private
   - Click "Publish"

---

## 📝 Suggested Repository Details

**Name:** `ai-recommender-system`

**Description:**
```
🎬📚 AI-powered book and movie recommender system with beautiful Streamlit web interface. Features NLP-based similarity search, mood-based filtering, and personalized recommendations.
```

**Topics/Tags:**
- `python`
- `streamlit`
- `machine-learning`
- `nlp`
- `recommender-system`
- `artificial-intelligence`
- `data-science`
- `tfidf`
- `movie-recommendation`
- `book-recommendation`

**About:**
"Smart recommendation engine using NLP and user preferences to suggest books and movies"

---

## 🎯 After Upload

### Update README with GitHub Links

Add this badge to the top of README.md:
```markdown
[![Python](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)](https://streamlit.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
```

### Add Screenshots

1. Take screenshots of the Streamlit interface
2. Create `screenshots` folder
3. Add images to README:
```markdown
## Screenshots

![Home](screenshots/home.png)
![Recommendations](screenshots/recommendations.png)
```

### Enable GitHub Pages (Optional)

1. Repository Settings → Pages
2. Deploy from: main branch
3. Folder: / (root)

---

## 🔄 Future Updates

After initial upload, use these commands to push changes:

```bash
# Check status
git status

# Stage changes
git add .

# Commit with message
git commit -m "Your commit message here"

# Push to GitHub
git push
```

---

## 🐛 Troubleshooting

### Issue: "Git not found"
**Solution:** Install Git from https://git-scm.com/downloads

### Issue: "Authentication failed"
**Solution:** 
- Use Personal Access Token instead of password
- Generate at: GitHub → Settings → Developer settings → Personal access tokens
- Or use SSH keys: https://docs.github.com/en/authentication/connecting-to-github-with-ssh

### Issue: "Repository already exists"
**Solution:** Use a different name or delete the existing repository

### Issue: "Permission denied"
**Solution:** Check if you're logged into the correct GitHub account

---

## ✅ Verification

After upload, check:
1. All files are visible on GitHub
2. README displays correctly
3. Code syntax highlighting works
4. License file is recognized

Your repository should be at:
```
https://github.com/YOUR_USERNAME/ai-recommender-system
```

---

## 🌟 Make it Stand Out

1. **Add a demo GIF** - Record your Streamlit app in action
2. **Create releases** - Tag versions (v1.0.0)
3. **Add issues/discussions** - Enable for community engagement
4. **Star your own repo** - To bookmark it
5. **Share it!** - Tweet, LinkedIn, etc.

---

**Ready to upload?** Choose your preferred method above and follow the steps! 🚀
