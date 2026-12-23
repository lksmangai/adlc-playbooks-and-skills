"""One module for each control. The gateway is the only caller; a control nothing calls is a declaration."""


class Refused(Exception):
    """A control said no. `control` names which one, so a test can assert the refusal and not a log line."""

    def __init__(self, control, reason):
        super().__init__(f"{control}: {reason}")
        self.control, self.reason = control, reason
