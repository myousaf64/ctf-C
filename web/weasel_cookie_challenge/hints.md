# Hints (tiered)

(Easy)
The site stores profile info in a cookie. Try inspecting cookies in your browser developer tools.

(Medium)
The cookie looks like random text but may be a common encoding. Look up Base64 decoding.

(Hard)
The site trusts client-supplied cookie JSON for authorization. Modify the cookie JSON, re-encode it to Base64, and set it as the cookie value. Then refresh /admin.
