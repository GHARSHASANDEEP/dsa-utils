class CustomHashMap:
    def __init__(self):
        self._data = {}

    def put(self, key, value):
        self._data[key] = value

    def get(self, key, default=None):
        return self._data.get(key, default)

    def remove(self, key):
        if key in self._data:
            del self._data[key]

    def contains(self, key):
        return key in self._data

    def keys(self):
        return list(self._data.keys())

    def size(self):
        return len(self._data)

    def __repr__(self):
        return f'CustomHashMap({self._data})'
