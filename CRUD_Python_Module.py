"""Create and read animal records in MongoDB."""

import logging
from collections.abc import Mapping

from bson.errors import BSONError
from pymongo import MongoClient
from pymongo.errors import PyMongoError


logger = logging.getLogger(__name__)


class AnimalShelter:
    """Provide reusable access to the Austin Animal Center collection."""

    def __init__(
        self,
        username,
        password,
        *,
        host="localhost",
        port=27017,
        database="aac",
        collection="animals",
        auth_source="admin",
    ):
        # The account is authenticated in admin and has access to aac.
        self.client = MongoClient(
            host=host,
            port=port,
            username=username,
            password=password,
            authSource=auth_source,
            serverSelectionTimeoutMS=5000,
        )
        self.collection = self.client[database][collection]

    def create(self, data):
        """Insert a document and return whether MongoDB acknowledged it."""
        if not isinstance(data, Mapping):
            return False

        try:
            # PyMongo may add an _id. Keep the caller's input unchanged.
            result = self.collection.insert_one(dict(data))
            return result.acknowledged
        except (BSONError, PyMongoError, TypeError, ValueError) as error:
            logger.warning("Could not insert the animal record: %s", error)
            return False

    def read(self, query):
        """Return all matching documents or an empty list."""
        if not isinstance(query, Mapping):
            return []

        try:
            # Consume the cursor here so callers receive a list.
            with self.collection.find(dict(query)) as cursor:
                return list(cursor)
        except (BSONError, PyMongoError, TypeError, ValueError) as error:
            logger.warning("Could not read animal records: %s", error)
            return []

    def update(self, query, changes):
        """Update one matching document and return the number modified."""
        try:
            result = self.collection.update_one(dict(query), dict(changes))
            return result.modified_count
        except (BSONError, PyMongoError, TypeError, ValueError) as error:
            logger.warning("Could not update the animal record: %s", error)
            return 0    
        
    def delete(self, query):
        """Delete one matching document and return the number removed."""
        if not isinstance(query, Mapping) or not query:
            return 0

        try:
            result = self.collection.delete_one(dict(query))
            return result.deleted_count
        except (BSONError, PyMongoError, TypeError, ValueError) as error:
            logger.warning("Could not delete the animal record: %s", error)
            return 0    