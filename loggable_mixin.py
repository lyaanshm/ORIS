class LoggableMixin:
    """Provides a simple activity logging method.""" #[R10] Code organisation 


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def log_action(self, action):
        print(f"[LOG] {self.name}: {action}")
