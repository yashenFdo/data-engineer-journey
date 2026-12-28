# Resume from any chat

1. Open index.html in the extracted folder. Add your result, evidence location, blocker and next action. Mark done only when you can demonstrate the result.
2. Open Backup and click Export progress. Move the latest download into this folder as progress.json. Keep the previous dated copy separately. The browser may forget its cache when you move files, change browser or clear data. Import the exported JSON on the new machine. Check the date before confirming replacement. JSON stores your entries, not code or evidence.
3. Tutor text produces a self-contained prompt. Review for personal data, then copy into any assistant. With no AI, open weeks/NN.md, predict the result, run py lab.py N and compare with the answer. Markdown checkboxes are a separate fallback.
4. If working in a private Git clone, pull before working. Keep exports outside the published folder. Only store a log in a private backup location. Review files before pushing. Do not commit secrets, customer records or textbooks.

    git pull --ff-only
    git status
    git add evidence
    git diff --cached --stat
    git commit -m "Record weekly evidence and next step"
    git push

Stage any other changed code explicitly. An extracted ZIP has no Git history. Use a separate clone for Git operations. Never overwrite your working copy with a fresh download. Keep a weekly dated copy on a second device. Test recovery by opening a copy, importing progress and running py lab.py test.

## No browser or AI

Copy these lines to a notebook or a new chat.

OrderFlow · strong Associate Data Engineer. Teach one idea in Sinhala + English. Ask one question at a time. Start from my last result, give a hint, let me try, then check against evidence. No solution before my attempt.
Current card / last result / code location / blocker / next step / minutes available.
