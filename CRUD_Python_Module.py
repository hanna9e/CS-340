# Example Python Code to Insert a Document

from pymongo import MongoClient
from pymongo.errors import PyMongoError
from bson.objectid import ObjectId

class AnimalShelter(object):
    """ CRUD operations for Animal collection in MongoDB """

    def __init__(self, username, password):
        # Initializing the MongoClient. This helps to access the MongoDB
        # databases and collections. This is hard-wired to use the aac
        # database and the animals collection. The username and password
        # are passed in when the object is created instead of being
        # hard-coded here.
        #
        # Connection Variables
        #
        USER = username
        PASS = password
        HOST = 'localhost'
        PORT = 27017
        DB = 'aac'
        COL = 'animals'
        #
        # Initialize Connection
        #
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (USER,PASS,HOST,PORT))
        self.database = self.client['%s' % (DB)]
        self.collection = self.database['%s' % (COL)]

    # Create a method to return the next available record number for use in the create method
    def get_next_rec_num(self):
        try:
            # Sort by rec_num descending and grab the highest one
            last = self.collection.find_one(
                {"rec_num": {"$exists": True}}, sort=[("rec_num", -1)]
            )
            if last is None:
                return 1
            return int(last["rec_num"]) + 1
        except PyMongoError as e:
            print("Could not get next record number: %s" % e)
            return None

    # Complete this create method to implement the C in CRUD.
    def create(self, data):
        # Input must be a non-empty dictionary
        if data is None or not isinstance(data, dict) or len(data) == 0:
            print("Nothing to save, because data parameter is empty")
            return False

        try:
            # Give the new document the next record number if it doesn't have one
            if "rec_num" not in data:
                next_num = self.get_next_rec_num()
                if next_num is not None:
                    data["rec_num"] = next_num

            result = self.database.animals.insert_one(data)  # data should be dictionary
            # acknowledged is True when MongoDB confirms the insert
            return result.acknowledged
        except PyMongoError as e:
            print("Insert failed: %s" % e)
            return False

    # Create method to implement the R in CRUD.
    def read(self, query):
        # find() needs a dictionary to filter on
        if query is None or not isinstance(query, dict):
            print("Query must be a dictionary")
            return []

        try:
            # find() returns a cursor, so convert it to a list of documents
            cursor = self.collection.find(query)
            return list(cursor)
        except PyMongoError as e:
            print("Read failed: %s" % e)
            return []

    # Create method to implement the U in CRUD.
    def update(self, query, new_values):
        # {} matches the whole collection, too easy to do by accident
        if query is None or not isinstance(query, dict) or len(query) == 0:
            print("Update needs a non-empty query")
            return 0
        if new_values is None or not isinstance(new_values, dict) or len(new_values) == 0:
            print("Nothing to update, because new_values is empty")
            return 0

        # update_many() rejects plain fields, so wrap them in $set for the caller
        if not any(key.startswith("$") for key in new_values):
            new_values = {"$set": new_values}

        try:
            result = self.collection.update_many(query, new_values)
            # modified_count skips docs that already had the new values
            return result.modified_count
        except PyMongoError as e:
            print("Update failed: %s" % e)
            return 0

    # Create method to implement the D in CRUD.
    def delete(self, query):
        # Same guard as update(): delete_many({}) would wipe the collection
        if query is None or not isinstance(query, dict) or len(query) == 0:
            print("Delete needs a non-empty query")
            return 0

        try:
            result = self.collection.delete_many(query)
            return result.deleted_count
        except PyMongoError as e:
            print("Delete failed: %s" % e)
            return 0
