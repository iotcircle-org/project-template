<!-- iotcircle:readme-overview:start -->
# Your Project Title

> A short description of the project\.

## Project at a Glance

| Item | Details |
|---|---|
| Student | Your Name |
| University | Your University |
| Programme | Master's Programme |
| Country | Country |
| Year | 2026 |
| Supervisor | Supervisor Name |
| Topics | IoT, Embedded Systems |
| Hardware | Device or platform |
| Software | Language or framework |
| Status | in\-progress |
<!-- iotcircle:readme-overview:end -->

## What did I build?
Describe the system in 3–5 sentences: what it does, who it is for, and the main technical idea.

## Why does it matter?
Describe the real problem or research motivation. Start with the need, not the technology.

## How does it work?
Add a system architecture figure and explain the data flow.

**Sensor / Input → Edge Device → Communication → Processing → Application / Output**

## Key Results
- Result or measurable achievement 1
- Result or measurable achievement 2
- Result or measurable achievement 3

<!-- iotcircle:readme-links:start -->
## See it in action
- **Repository:** Not provided
- **Live application:** Not provided
- **Recorded demonstration:** Not provided
- **Thesis / report:** Not provided
- **Resume / CV:** Not provided
<!-- iotcircle:readme-links:end -->

## Documentation
1. [Problem](docs/01-problem.md)
2. [Idea](docs/02-idea.md)
3. [System Design](docs/03-system-design.md)
4. [Hardware](docs/04-hardware.md)
5. [Software](docs/05-software.md)
6. [Build & Implementation](docs/06-build.md)
7. [Experiments](docs/07-experiments.md)
8. [Results](docs/08-results.md)
9. [Reflection](docs/09-reflection.md)

## Reproduce this project
1. Prepare the hardware.
2. Install the required software.
3. Configure the system.
4. Run the code.
5. Validate the output.

## What I learned
Summarize the most important lessons. See the detailed reflection for more.

---
### IoT Circle
This project follows the **IoT Circle** documentation model:

**Build → Document → Share → Be Visible.**

Replace all placeholder content before publishing.

## Submitting as a team

Use one repository, one website and one submission. For solo work leave `teammates` empty.
For a group, set `student` to the lead and edit these fields in project.json with everyone's permission.

```json
{
  "lead_contribution": "Built the sensor board and calibrated the probes",
  "teammates": [
    {"name": "Alex Chen", "contribution": "Implemented MQTT and tested reconnection"}
  ]
}
```

Run `python scripts/sync_project.py` and commit the generated files. Check Home, About and the README.
Never commit account emails. Each person should complete their IoT Circle profile first.
The lead selects Group on [Submit](https://iotcircle.org/join.html#submit) and enters up to nine teammates' account emails privately.
Each teammate opens [Account](https://iotcircle.org/account.html) and reviews their public credit before admin review.
A decline closes the submission so the lead can correct it and resubmit. Website credit does not grant GitHub access.

## From the form to your website

On [Submit](https://iotcircle.org/join.html#submit), download project.json and save it at the root of your own repository. You can also import that file to fill the form. Review the public fields before committing. Enter private account emails and confirmations only on the form.

- `bio` is a short introduction to the student or team lead for the About page.
- `summary` describes the project.
- `demo` is an optional live application or interactive dashboard.
- `video` is a public recording that demonstrates the working project for at least 120 seconds. Set `video_seconds` to its length.
- `project_url` points to your published documentation website.

After editing, run `python scripts/sync_project.py`, check the generated pages, commit the changes and publish through GitHub Pages.
