class PlatformAdapter:
    """Base adapter. Concrete Android/Linux/etc. adapters belong here."""

    def capabilities(self):
        return {}
