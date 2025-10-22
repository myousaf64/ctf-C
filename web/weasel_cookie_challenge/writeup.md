# Solution — Cookie Monster (WEASEL)

## Steps
1. Visit the site and open browser devtools → Application → Cookies. Look for cookie named `profile`. Value: `eyJ1c2VybmFtZSI6InN0dWRlbnQxIiwicm9sZSI6InVzZXIifQ==`
2. Base64-decode that value:
   ```json
   {"username":"student1","role":"user"}
