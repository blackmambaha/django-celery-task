import time

class RequestTimeMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start = time.time()
        response = self.get_response(request)
        cost = time.time() - start
        cost_ms = cost * 1000
        print(f"【请求日志】path={request.path}, 耗时={cost_ms:.2f} ms")
        return response