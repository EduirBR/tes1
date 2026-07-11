from rest_framework.throttling import UserRateThrottle
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response

class ThrottleClass(UserRateThrottle):

    rate = [2,120]
    def parse_rate(self, rate):
        return (rate[0], rate[1])

class CustomPaginationClass(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100

    def get_next_link(self):
        page_number = self.page.next_page_number() if self.page.has_next() else None
        if page_number:
            return f"{self.request.path}?{self.page_query_param}={page_number}"
        return None

    def get_previous_link(self):
        page_number = self.page.previous_page_number() if self.page.has_previous() else None
        if page_number:
            return f"{self.request.path}?{self.page_query_param}={page_number}"
        return None


    def get_paginated_response(self, data):
        return Response({
            'data':{'total': self.page.paginator.count,
            'page': self.page.number,
            'total_pages': self.page.paginator.num_pages,
            'page_size': self.get_page_size(self.request),
            'next': self.get_next_link(),
            'previous': self.get_previous_link(),
            'data': data,}
        })
