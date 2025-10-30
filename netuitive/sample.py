
class Sample(object):

    """
        A data point of the Metric
        :param metricId: Metric FQN
        :type metricId: string
        :param timestamp: Timestamp for the sample
        :type timestamp: int
        :param value: Value of the sample
        :type value: float
        :param min: Minimum of the sample
        :type min: float
        :param max: Maximum of the sample
        :type max: float
        :param avg: Average of the sample
        :type avg: float
        :param sum: Sum of the sample
        :type sum: float
        :param cnt: Count of the sample
        :type cnt: float
    """

    def __init__(self, metricId, timestamp, val=None, min=None, max=None, avg=
        None, sum=None, cnt=None):
        """TODO: Implement this function"""
        self.metricId = metricId
        self.timestamp = timestamp
        self.value = val
        self.min = min
        self.max = max
        self.avg = avg
        self.sum = sum
        self.cnt = cnt
