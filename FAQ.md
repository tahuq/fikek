# fikek FAQ

Frequently asked questions about fikek, the Python helper for orientation tag on image metadata, with short direct answers.

**Does fikek modify my files?**

No. It reads input and prints a report; with a fix flag it writes a new file next to the input.

**Is the output stable between runs?**

Yes. Findings are sorted, so identical input gives identical output, which keeps CI diffs clean.

**Which Python versions are supported?**

Current releases are tested on the versions listed in the usage guide.

**How large can the input be?**

It processes one tag at a time where the format allows, so memory stays roughly flat.

**Why only orientation tag?**

Doing one job keeps the code small enough to read in one sitting and easy to audit.

