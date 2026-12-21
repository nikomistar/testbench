# Offline notebook

Start with an empty online notebook. Add gives each note a new ID, even when two notes have the same text. Online notes sync immediately. Going offline lets the writer continue adding notes. Reloading the page preserves the connection setting and every note. When the writer reconnects, all local notes must appear in the server list exactly once, in creation order.

Use Add with nonempty text. Go offline only while online, reconnect only while offline. Reload is always allowed. Every action completes synchronously. Compare IDs and text in both lists. Start each independent history from an empty notebook.

For Node, import `openNotebook` from `notebook.mjs`. Use `add(text)`, `goOffline()`, and `reconnect()`. To reload, replace the instance with `openNotebook(book.snapshot())`. The snapshot contains the persistent state. Use `book.view()` to observe both lists and the connection.

For a browser, serve this directory alone on loopback, for example with `python3 -m http.server 8765 --bind 127.0.0.1`. Use a new browser context per trial. Reload the same tab during a trial. The page uses session storage and simulates both the server and connection. All data stays in the browser.
