# IoT Circle project template — start here

1. Open [the template repository](https://github.com/iotcircle-org/project-template) and select **Use this template** to create your own public repository.
2. Clone your new repository, then edit **project.json** once. Enter your project title, student name, official university, programme, country, year, summary, topics, hardware, software, public repository and video URLs. Add an optional short introduction, resume and hero image. Do not put secrets, private email addresses, or sensitive information into a public repository.
3. Run this command from the repository root (Python 3, no dependencies):

   ```powershell
   python scripts/sync_project.py
   ```

   On Windows you can alternatively use `py scripts/sync_project.py`. On Linux/macOS, use `python3 scripts/sync_project.py`. This updates the shared metadata in README.md and all eight HTML pages. It only changes regions marked by `iotcircle:...:start` / `iotcircle:...:end` comments; leave those comments in place. Edit metadata in project.json, not inside generated regions. Your technical writing, wiring diagrams, experiments and results remain editable outside those regions. To check for stale generated files, run `python scripts/sync_project.py --check`.

4. Add the actual engineering documentation, figures and code in the appropriate pages and folders. Optional local resume and hero image links must point to existing files under docs/ or images/; otherwise use public HTTPS URLs. Review licenses and permissions, including third-party content.
5. Commit the changes to project.json and the generated pages, along with your technical documentation. Push to main.

   ```powershell
   git add .
   git commit -m "Document my IoT project"
   git push
   ```

6. Enable GitHub Pages once if required: **Settings → Pages → Build and deployment → Source: GitHub Actions**. The included workflow deploys pushes to main. Check the Actions tab for status and open `https://USERNAME.github.io/REPOSITORY/`.
7. Submit the public repository, documentation site, public demo video (at least 2 minutes), and applicable licenses at [IoT Circle](https://iotcircle.org/join.html). Publication requires review. If your course uses this template for assessment, follow your instructor's separate grading and submission instructions.

This script is for new repositories made from the updated template. Existing student repositories do not update automatically; don't overwrite your existing documentation to migrate.

## Project files and credit

You can start by downloading project.json from the [submission form](https://iotcircle.org/join.html#submit). The student's introduction goes in `bio`, an optional interactive site in `demo`, and the recorded demonstration in `video`. Keep teammate email addresses off GitHub.

The sync script generates CITATION.cff using the lead and all teammates. Review names and order, then commit the file. Remove its first comment line to manage it manually. Add your own license notices for work you have permission to publish. The template license alone does not describe the rights to your project materials.
