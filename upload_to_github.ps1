# Set encoding to UTF8 for better compatibility with special characters
$OutputEncoding = [System.Text.Encoding]::UTF8

# Initialize Git
Write-Host "Initializing Git..."
git init

# Add all files (excluding those in .gitignore)
Write-Host "Adding files..."
git add .

# Initial Commit
Write-Host "Committing changes..."
git commit -m "Initial commit - COVID-19 SIRV Mathematical Modeling Project"

# Create 'main' branch
Write-Host "Creating main branch..."
git branch -M main

# Add Remote Origin
Write-Host "Adding remote origin..."
$RemoteUrl = "https://github.com/ammarhnfi/Project1TK3.git"
# If origin already exists, replace it
if (git remote get-url origin 2>$null) {
    git remote set-url origin $RemoteUrl
} else {
    git remote add origin $RemoteUrl
}

# Push to GitHub
Write-Host "Pushing to GitHub..."
git push -u origin main

Write-Host "Upload process complete!"
