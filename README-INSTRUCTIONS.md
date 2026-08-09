# Enable Automatic Student Project Deployment

This package upgrades the IoT Circle `project-template` into a self-deploying static website.

## Copy these files into `project-template`

```text
project-template/
├── index.html
├── .nojekyll
├── assets/
│   └── css/
│       └── project-style.css
└── .github/
    └── workflows/
        └── deploy-pages.yml
```

Keep the existing IoT Circle files (`README.md`, `project.json`, `docs/`, `code/`, `hardware/`, `images/`, etc.).

## Test in the template repository

After copying the files:

```powershell
git add .
git commit -m "Add automatic GitHub Pages deployment"
git push
```

## Important: one-time Pages setting

For the repository used for testing:

1. Open GitHub repository **Settings**.
2. Select **Pages**.
3. Under **Build and deployment**, set **Source** to **GitHub Actions**.

The included workflow runs on every push to `main`.

## Student workflow

After a student creates a new repository using **Use this template**, they may need to enable GitHub Pages once:

**Settings → Pages → Source → GitHub Actions**

After that, pushes to `main` automatically redeploy the project website.

The expected project URL is:

```text
https://USERNAME.github.io/REPOSITORY/
```

## First test

Use your existing `smart-environment-monitor` repository after the template is updated, or create a fresh repository from the updated template.

This version intentionally uses a minimal project page. Once automatic deployment is verified, replace the visual/content structure with the final student template without changing the workflow.
