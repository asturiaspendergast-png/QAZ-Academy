CURRENT_SCHEMA = 1

class SchemaMigrator:
    def migrate(self, state, version):
        if version == CURRENT_SCHEMA:
            return state
        raise ValueError(f"Unsupported migration path: {version} -> {CURRENT_SCHEMA}")
