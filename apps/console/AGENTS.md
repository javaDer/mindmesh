# Web Console Agent Instructions

- Treat the Console as an untrusted client of the Gateway; it cannot establish tenant or actor identity.
- Do not connect browser code directly to PowerMem, PostgreSQL, Redis, or object storage.
- Preserve accessibility, clear permission feedback, and visible audit consequences in future UI work.
- The v0.1 package is a scaffold only; do not add CI commands that imply Next.js is already installed.
