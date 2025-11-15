# GitHub Setup Guide

## Step 1: Create GitHub Repository

1. Go to https://github.com
2. Click "+" button (top right) → "New repository"
3. Fill in:
   - **Repository name**: `yolo-attendance-system`
   - **Description**: `YOLO-based face recognition attendance system with real-time detection`
   - **Privacy**: Choose Public or Private
   - **DO NOT** check "Add a README file" (we already have one)
   - **DO NOT** add .gitignore (we already have one)
   - **DO NOT** add license (optional later)

4. Click "Create repository"

## Step 2: Update Remote URL

After creating the repository, GitHub will show you commands. Use this one:

```bash
git remote set-url origin https://github.com/YOUR_USERNAME/yolo-attendance-system.git
```

Replace `YOUR_USERNAME` with your actual GitHub username.

## Step 3: Push to GitHub

```bash
git push -u origin main
```

## Alternative: If You Want to Start Fresh

If you prefer to use GitHub's commands instead:

1. After creating repository, GitHub will show you these commands:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/yolo-attendance-system.git
   git branch -M main
   git push -u origin main
   ```

2. Since we already have the repository set up, just run:
   ```bash
   git push -u origin main
   ```

## What Will Be Pushed

- ✅ 58 files (7,163 lines of code)
- ✅ Organized folder structure
- ✅ Complete YOLO attendance system
- ✅ Documentation and setup files
- ✅ Configuration files
- ✅ Startup scripts

## After Push

You can view your repository at:
`https://github.com/YOUR_USERNAME/yolo-attendance-system`

## Troubleshooting

### If you get "Authentication failed":
- Set up GitHub Personal Access Token
- Or use GitHub Desktop application

### If you get "Repository not found":
- Double-check your username in the URL
- Make sure repository exists on GitHub

### If you get "Permission denied":
- Make sure you have push access to the repository
- Check if repository is private and you're a collaborator
