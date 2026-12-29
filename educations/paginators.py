from rest_framework.pagination import PageNumberPagination


class CoursePaginations(PageNumberPagination):
    page_size = 10
    max_page_size = 20
    page_size_query_param = 'course_page_size'
