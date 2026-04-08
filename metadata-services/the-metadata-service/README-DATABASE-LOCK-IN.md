4. Database lock-in — how to avoid it properly

Golden rule:

Never let application logic depend on database features.

Example of lock-in:

stored procedures
vendor-specific JSON syntax
vendor-specific indexes
ORM magic assumptions

Instead:

create:

storage adapter layer

Example:

metadata-service/
    storage/
        interface.py
        postgres.py
        sqlite.py
        neo4j.py

Your service imports:

from storage.interface import MetadataStorage

NOT:

import psycopg

Now DB becomes swappable.
