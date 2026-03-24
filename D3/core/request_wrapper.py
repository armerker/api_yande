import requests
import allure


class RequestWrapper:
    def __init__(self, base_url: str, auth_token: str = None):
        self.base_url = base_url
        self.auth_token = auth_token
        self.session = requests.Session()
        if auth_token:
            self.session.headers.update({"Authorization": f"OAuth {auth_token}"})
        self.session.headers.update({"Content-Type": "application/json"})

    def _log_request(self, method: str, url: str, **kwargs):
        with allure.step(f"{method} {url}"):
            allure.attach(method, name="Method", attachment_type=allure.attachment_type.TEXT)
            allure.attach(url, name="URL", attachment_type=allure.attachment_type.TEXT)
            if "json" in kwargs:
                allure.attach(str(kwargs["json"]), name="Request Body", attachment_type=allure.attachment_type.JSON)
            if "params" in kwargs:
                allure.attach(str(kwargs["params"]), name="Request Params", attachment_type=allure.attachment_type.TEXT)

    def _log_response(self, response: requests.Response):
        allure.attach(str(response.status_code), name="Response Status", attachment_type=allure.attachment_type.TEXT)
        try:
            response_json = response.json()
            allure.attach(str(response_json)[:1000], name="Response Body", attachment_type=allure.attachment_type.JSON)
        except:
            allure.attach(response.text[:1000], name="Response Text", attachment_type=allure.attachment_type.TEXT)

    def request(self, method: str, url: str, **kwargs) -> requests.Response:
        self._log_request(method, url, **kwargs)
        response = self.session.request(method, url, **kwargs)
        self._log_response(response)
        return response

    def get(self, url: str, **kwargs) -> requests.Response:
        return self.request("GET", url, **kwargs)

    def post(self, url: str, **kwargs) -> requests.Response:
        return self.request("POST", url, **kwargs)

    def put(self, url: str, **kwargs) -> requests.Response:
        return self.request("PUT", url, **kwargs)

    def delete(self, url: str, **kwargs) -> requests.Response:
        return self.request("DELETE", url, **kwargs)