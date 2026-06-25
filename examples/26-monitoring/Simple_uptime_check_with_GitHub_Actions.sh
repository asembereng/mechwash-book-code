# .github/workflows/uptime.yml
name: Uptime Check

on:
  schedule:
    - cron: "*/5 * * * *"   # every 5 minutes

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - name: Check health endpoint
        run: |
          STATUS=$(curl -s -o /dev/null -w "%{http_code}" https://mechwash.app/health/)
          if [ "$STATUS" != "200" ]; then
            echo "Health check failed: $STATUS"
            exit 1
          fi
          echo "Health check passed: $STATUS"
