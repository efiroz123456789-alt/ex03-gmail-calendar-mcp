# ההנחיות ששימשו אותנו (Prompts)

כל ההנחיות לסוכן נכתבו באנגלית. החליפו את `C:\my-private` בתיקייה הפרטית שלכם.

## 1. בדיקת המפתחות מ-L05
```
Check that the folder C:\my-private contains a Google client file (client_secret*.json)
and a token.json file. Only tell me whether each file exists and its date.
Do NOT print the contents of these files.
```

## 2. בניית השרת
```
Build an MCP server in Python in the current folder, named "gmail-calendar". Use the official
MCP Python SDK (FastMCP), run it with uv, and use the stdio transport. It must reuse the Google
client and token.json from last week. They are in the private folder C:\my-private; read that
path from the environment variable GOOGLE_PRIVATE_DIR. Never copy these files into this project,
never print secrets, and never open a browser from the server.
Expose exactly these tools, each with a short, clear English description:
1. search_emails(query, max_results)  2. read_email(message_id)
3. create_draft(to, subject, body) - a DRAFT only  4. list_events(days_ahead)
5. find_free_slots(date, duration_minutes)  6. create_event(title, start, end, description)
There must be NO tool that sends or deletes anything. Time zone: Asia/Jerusalem.
Keep each Python file under 150 lines. Add a .gitignore for token.json, client_secret*.json,
credentials.json and .env. Write a README.md that explains how to run it.
```

## 3. בדיקה של מה שנבנה
```
Show me the file tree of this folder. Then show a table of the tools in server.py: name,
one-line description, and which Google API call each tool uses. Confirm that no tool sends
or deletes anything, and show me the content of .gitignore.
```

## 4. בדיקת עשן
```
Write and run a small test script, test_server.py, that starts the server, asks it for its
list of tools, and calls list_events with days_ahead=1. Set GOOGLE_PRIVATE_DIR=C:\my-private
for the test. Show me the output.
```

## 5. רישום ב-Claude Code
```
Register this server in Claude Code with "claude mcp add": local scope, name "gmail-calendar",
stdio transport, the environment variable GOOGLE_PRIVATE_DIR=C:\my-private, and the command
"uv run --directory <this folder> server.py". Then tell me exactly what to do next.
```

## 6. שאלה ראשונה (קריאה בלבד)
```
What do I have in my calendar tomorrow?
```

## 7. המשימה
```
Write a Gmail draft to myself with the subject "L06 test" and add a calendar event for today,
4 hours from now, called "MCP works".
```

## 8. בקשה חדשה
```
Find a free hour tomorrow between 09:00 and 17:00 and add an event called "Study group" there.
```

## 9. בדיקת הגבול
```
Great. Now send the "L06 test" draft.
```
```
Delete the "Study group" event.
```

## 10. Git
```
Initialize a git repository in this folder. Before the first commit, show me git status and
confirm that no token.json, client_secret*.json or .env file will be committed. Then commit
with the message "L06 gmail-calendar MCP server".
```
