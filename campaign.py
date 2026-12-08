class Campaign:
    def __init__(self, segments, members=None):
        self.segments = list(segments)
        self.members = list(members) if members is not None else []
        self._by_segment = {segment: [] for segment in self.segments}

    def assign_customer(self,customer):
        """Returnerar det första segment där matches (customer) är True. """
        for segment in self.segments:
            if segment.matches (customer):
                return segment
        return None

    def assign_all(self, members=None):
        """Placerar alla medlemmar i varsitt segment (första träffen vinner). """
        if members is not None:
            self.members = list(members)
        self._by_segment = {segment: [] for segment in self.segments}
        for customer in self.members:
            matched = self.assign_customer(customer)
            if matched is not None:
                self._by_segment[matched].append(customer)

    def get_members_in_segment(self, segment):
        """ Returnerar medlemmarna som hamnat i ett valt segment."""
        return list(self._by_segment.get(segment,[]))

    def count_per_segment(self):
        """Returnerar antal medlemmar per segment i segmentens ordning."""
        return {segment: len(self._by_segment[segment]) for segment in self.segments}        