## Concert watcher

This project fetches music events in Sweden from Ticketmaster and finds events
whose artists appear in `src/config/favorites.json`. It can be run as a script
or as an MCP server, so an AI assistant such as Claude can search for concerts
and manage the favorites list.

### Setup

1. Install dependencies with `pip install -r requirements.txt`.
2. Create a `.env` file in the project root containing:

	```text
	TICKETMASTER_API_KEY=your_api_key
	EMAIL_ADDRESS=your_address@gmail.com
	EMAIL_APP_PASSWORD=your_app_password
	```

	The email settings are only needed for email notifications. Use a Google
	[app password](https://myaccount.google.com/apppasswords), not your normal
	password. Emails are sent to `EMAIL_ADDRESS` unless you also set `EMAIL_TO`.

### Favorite bands

The favorite bands are stored in `src/config/favorites.json` as a list of names.
Edit the file directly, or add bands through the MCP server (see below). Use the
artist's name as it is spelled on Ticketmaster so events can be matched.

### Running the script

Run the watcher from the project root:

	```text
	python src/pipeline/search.py
	```

The output includes the matching band, event, date, venue, and Ticketmaster URL.

### Getting an email

To search and email yourself the matching concerts, run from the project root:

	```text
	python src/pipeline/notify.py
	```

Each concert is only emailed once. The IDs of concerts already sent are stored in
`data/sent_events.json`; delete that file to be emailed about all of them again.
No email is sent if there is nothing new.

### Weekly run on GitHub Actions

`.github/workflows/weekly.yml` runs the email script every Monday. Add these
repository secrets under Settings > Secrets and variables > Actions:
`TICKETMASTER_API_KEY`, `EMAIL_ADDRESS`, `EMAIL_APP_PASSWORD` and, optionally,
`EMAIL_TO`.

Each run commits the updated files in `data/`, so run `git pull` before working
on the code. You can also start a run by hand from the Actions tab.

### Running the MCP server

`src/mcp_server.py` exposes the project as an MCP server with these tools:

- `list_favorite_bands` returns the current favorites list.
- `find_favorite_concerts_in_sweden` finds upcoming events in Sweden featuring
  a favorite band.
- `add_favorite_band` adds an artist to `favorites.json`. It warns if
  Ticketmaster has no artist with exactly that name.

To try the tools in the MCP Inspector, run from the project root:

	```text
	mcp dev src/mcp_server.py
	```

To connect the server to Claude Code, run from the project root:

	```text
	claude mcp add concert-watcher -- python -m src.mcp_server
	```
