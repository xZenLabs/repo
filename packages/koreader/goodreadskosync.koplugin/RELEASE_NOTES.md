# v2.0.11 · 2026-12-27


- **Kindle sign-in works again.** Fixed the login flow so signing in with your email, password, and OTP (when requested) works on the Kindle itself.

# v2.0.10 · 2026-12-27


- **No more unexpected password-reset prompt.** Goodreads/Amazon sometimes says "Password reset required" before it will sign an account in; that OTP email is a password-reset flow ("Goodreads Password Assistance"), not a normal login code. The plugin now stops and says so clearly instead of walking you into setting a new password. Normal email OTP sign-in is still supported on the device.

# v2.0.9 · 2026-12-27


- **The OTP prompt now appears on the device.** Fixed the login hand-off so after Goodreads sends the email One Time Password (OTP), the plugin shows the prompt to enter it (and the email address to check) and can finish signing in on the device.

# v2.0.8 · 2026-12-27


- **Sign in with the email One Time Password (OTP) on the device.** When Goodreads now asks for an email OTP during login, the plugin requests it automatically, shows which email address to check on screen, lets you enter the code on the device, and finishes signing in. If Goodreads also asks you to set a new password first, the plugin walks through that on the device too.
- **OTP prompts tell you where to look.** When a verification code is sent to your email, the prompt shows the email address to check.

# v2.0.7 · 2026-12-27


- **Goodreads sync works again.** Goodreads started showing a browser check on some pages, which stopped reading progress, shelf changes, and ratings from being sent. The plugin now works around that check when it can, and gives a clearer message when Goodreads blocks it.
- **Your sync updates appear right away.** A speed-up in 2.0.6 could leave the plugin showing old data after a background sync. Fixed.
- **Page-based tracking sends the right page.** A missed hand-off made page tracking fall back to percentages. Fixed.
- If Goodreads asks you to sign in after updating, sign in once to refresh your session.
