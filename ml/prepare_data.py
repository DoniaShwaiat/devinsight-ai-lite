from pathlib import Path
import pandas as pd

DATA = {
"bug": [
"The app crashes when I click the login button",
"Saving a new issue returns error 500",
"The delete button does nothing",
"Dates are shown in the wrong order",
"The form accepts an empty title",
"Search returns results that do not match",
"The page stays blank after refresh",
"Status changes are lost after reload",
"Arabic text appears as question marks",
"The same issue is created twice on submit",
"The filter ignores the selected priority",
"Logout fails and the session stays open"],
"feature": [
"Please add a dark mode option",
"I would like to export issues to CSV",
"Add email notifications for new comments",
"It would be useful to assign tags to issues",
"Allow users to attach screenshots",
"Please support sorting by creation date",
"Add a dashboard with issue statistics",
"We need a way to archive old issues",
"Add keyboard shortcuts for common actions",
"Let users save their favorite filters",
"Please add an Arabic language interface",
"Support bulk editing of several issues"],
"documentation": [
"The README does not explain how to install the project",
"API endpoints are missing example requests",
"The setup guide lists the wrong Python version",
"There is a typo in the installation instructions",
"Please document the environment variables",
"The database schema is not described anywhere",
"The run command in the docs is outdated",
"No explanation of the response error codes",
"The contribution guide is missing",
"A link in the README points to a missing page",
"The user guide does not mention filtering",
"Add comments explaining the data models"],
"performance": [
"The issue list takes ten seconds to load",
"Search is very slow with many records",
"The server uses too much memory",
"Saving an issue takes too long",
"The page freezes while scrolling the table",
"CPU usage stays high when the app is idle",
"The first request after startup is extremely slow",
"Database queries slow down the dashboard",
"Response time grows as more users connect",
"Loading the statistics page lags badly",
"The browser becomes unresponsive with large lists",
"Filtering takes several seconds to respond"],
}

rows, group = [], 0
for label, texts in DATA.items():
    for text in texts:
        group += 1
        rows.append((text, label, group))
        rows.append((f"Hello team, {text.lower()}. Thanks", label, group))
rows.append(("", "bug", 0))  # missing text, to be removed later

folder = Path(__file__).parent
df = pd.DataFrame(rows, columns=["text", "label", "group_id"])
df.to_csv(folder / "issues.csv", index=False)

(folder / "DATA.md").write_text("""# Dataset
Source: fictional issue reports written with AI assistance. No personal data.
License: CC0 1.0.

## Label rules
- bug: existing behaviour is broken or wrong
- feature: a request for new behaviour
- documentation: docs or code comments are missing or wrong
- performance: it works, but is slow or uses too many resources

group_id: rewordings of one report share an id and stay in the same split.
""", encoding="utf-8")

print(df["label"].value_counts())
print("Rows:", len(df))