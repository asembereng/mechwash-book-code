# Watch for changes and rebuild CSS
./bin/tailwindcss -i static/css/input.css -o static/css/output.css --watch

# Or via Makefile shortcut
make tailwind-watch
