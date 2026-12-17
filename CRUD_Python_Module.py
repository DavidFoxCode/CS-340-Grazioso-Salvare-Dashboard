from urllib.parse import quote_plus

from pymongo import MongoClient
from pymongo.errors import PyMongoError


class AnimalShelter(object):
    """CRUD operations for the animals collection in MongoDB."""

    def __init__(self, user="aacuser", password="0000", host="localhost", port=27017, db="aac", col="animals"):
        """
        Initialize the MongoClient connection and bind database and collection references.

        Args:
            user (str): MongoDB username (defaults to 'aacuser').
            password (str): MongoDB password for the user (defaults to '0000').
            host (str): MongoDB host address (defaults to 'localhost').
            port (int): MongoDB port (defaults to 27017).
            db (str): Target database name (defaults to 'aac').
            col (str): Target collection name (defaults to 'animals').

        Raises:
            PyMongoError: If MongoDB cannot be reached or the login is rejected.
        """
        # Connection variables for authentication and collection targeting
        self.user = user
        self.password = password
        self.host = host
        self.port = port
        self.db_name = db
        self.col_name = col

        # Connect using URI authentication against admin authSource.
        # quote_plus() escapes special characters (such as @ or :) in the
        # user name and password so they do not break the URI.
        connection_uri = (
            f"mongodb://{quote_plus(self.user)}:{quote_plus(self.password)}"
            f"@{self.host}:{self.port}/?authSource=admin"
        )
        self.client = MongoClient(connection_uri, serverSelectionTimeoutMS=5000)

        # MongoClient connects lazily, so send a ping now. A wrong password,
        # host, or port raises an error here instead of on the first CRUD call.
        self.client.admin.command("ping")

        self.database = self.client[self.db_name]
        self.collection = self.database[self.col_name]

    def create(self, data):
        """
        Insert a single document into the configured MongoDB collection.

        Args:
            data (dict): Key/value dictionary representing the document to insert.

        Returns:
            bool: True if insertion is acknowledged and succeeds, otherwise False.
        """
        # Validate input is a non-empty dictionary before calling insert_one()
        if not isinstance(data, dict) or len(data) == 0:
            return False

        try:
            # insert_one() adds an "_id" key to the dictionary it is given.
            # Inserting a copy keeps the caller's dictionary unchanged, so it
            # can be reused without a duplicate-key error.
            insert_result = self.collection.insert_one(dict(data))
            return bool(insert_result.acknowledged and insert_result.inserted_id is not None)
        except PyMongoError as error:
            print(f"Error inserting document: {error}")
            return False

    def read(self, query):
        """
        Query documents from the configured MongoDB collection using find().

        Args:
            query (dict): Key/value lookup filter passed to MongoDB find().

        Returns:
            list: Matching documents as a Python list, or an empty list if none/error.
        """
        # Normalize None to an empty filter dictionary; reject non-dictionary inputs
        if query is None:
            query = {}
        elif not isinstance(query, dict):
            return []

        try:
            # Use find() to retrieve a cursor and convert it into a list
            cursor = self.collection.find(query)
            return list(cursor)
        except PyMongoError as error:
            print(f"Error reading documents: {error}")
            return []

    def update(self, query, new_values):
        """
        Update every document in the configured MongoDB collection that matches a query.

        Args:
            query (dict): Key/value lookup filter used to find the documents to change.
            new_values (dict): Changes in the form accepted by update_many(),
                e.g. {"$set": {"outcome_type": "Adoption"}}. Plain key/value
                pairs with no "$" operator, e.g. {"name": "Rex"}, are wrapped in "$set".

        Returns:
            int: Number of documents modified, or 0 if none/error.
        """
        # Validate both arguments are dictionaries and the update is not empty
        if not isinstance(query, dict) or not isinstance(new_values, dict) or len(new_values) == 0:
            return 0

        # update_many() needs an operator such as "$set"; add one if it is missing
        if not any(str(key).startswith("$") for key in new_values):
            new_values = {"$set": new_values}

        try:
            update_result = self.collection.update_many(query, new_values)
            return update_result.modified_count
        except (PyMongoError, ValueError) as error:
            # ValueError is raised by PyMongo for a badly formed update document
            print(f"Error updating documents: {error}")
            return 0

    def delete(self, query):
        """
        Remove every document in the configured MongoDB collection that matches a query.

        Args:
            query (dict): Key/value lookup filter used to find the documents to remove.

        Returns:
            int: Number of documents removed, or 0 if none/error.
        """
        # An empty filter {} matches every document, so delete_many({}) would
        # erase the whole collection. Refuse empty or non-dictionary input.
        if not isinstance(query, dict) or len(query) == 0:
            print("Delete refused: query must be a non-empty dictionary.")
            return 0

        try:
            delete_result = self.collection.delete_many(query)
            return delete_result.deleted_count
        except PyMongoError as error:
            print(f"Error deleting documents: {error}")
            return 0

    def close(self):
        """Close the connection to MongoDB."""
        self.client.close()
