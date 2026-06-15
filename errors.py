class AayuRuntimeError(Exception):
    def __init__(self, message, node=None, suggestion=None):
        super().__init__(message)
        self.message = message
        self.node = node
        self.suggestion = suggestion

def format_error(err):
    msg = f"Runtime Error: {err.message}"
    if err.node:
        msg += f"\n  at line {err.node.line}, column {err.node.column} in {err.node.file}"
    if err.suggestion:
        msg += f"\n  Suggestion: {err.suggestion}"
    return msg
