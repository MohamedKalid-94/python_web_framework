"""A tiny Flask extension that measures request time."""

from time import perf_counter

from flask import g


class RequestTimer:
    """Add an X-Response-Time header to every response."""

    def init_app(self, app):
        """Connect the extension to an application."""
        app.before_request(self._start)
        app.after_request(self._stop)
        app.extensions["request_timer"] = self

    def _start(self):
        """Record when the request began."""
        # g holds data for the current request only.
        g.start_time = perf_counter()

    def _stop(self, response):
        """Add the elapsed time to the response."""
        start = g.get("start_time")

        if start is not None:
            elapsed = (perf_counter() - start) * 1000
            response.headers["X-Response-Time"] = f"{elapsed:.2f} ms"

        return response