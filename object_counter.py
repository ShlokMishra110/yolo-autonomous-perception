from collections import defaultdict

class ObjectCounter:
    def __init__(self):
        self.counts = defaultdict(int)

    def update(self, detections, class_names):
        self.counts.clear()

        for cls in detections:
            label = class_names[int(cls)]
            self.counts[label] += 1

        return self.counts