class TimeMap:

    def __init__(self):
        self.data = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.data:
            self.data[key].append((value, timestamp))
        else:
            self.data[key] = [(value, timestamp)]

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.data:
            return ""
        values = self.data[key]

        l = 0
        r = len(values)-1
        latestT = -1
        latestV = ""
        while l <= r:
            m = (l+r) // 2
            v, t = values[m]
            # print(self.data, l, r, m, v,t)

            if t <= timestamp:
                if t > latestT:
                    latestT = t
                    latestV = v
                l = m+1
            if t > timestamp:
                r = m-1
        return latestV
