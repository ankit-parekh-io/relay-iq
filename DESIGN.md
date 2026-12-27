# Feature 17 • Paginated issue list
Return a page of issue titles plus a continuation cursor. The final page must represent a missing cursor as null. Preserve the request identifier on all pages. The client normalizes these wire fields into items, next and trace.

Team rule R1: use snake_case for wire names.
Team rule R2: use a required, nullable next cursor.
Team rule R3: include a request identifier.
ADR-17: select the team's plural-collection, forward-cursor and request-ID vocabulary. The API agent resolves this ticket to a concrete schema. The client must retrieve the approved record before generating its integrated build.
