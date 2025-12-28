from keywords.common_keywords import CommonKeywords


class KeywordExecutor:
    def __init__(self):
        self.keywords = CommonKeywords()

    def execute(self, step):
        keyword = step["keyword"]
        locator = step["locator"]
        value = step["value"]

        if keyword == "open_browser":
            self.keywords.open_browser()
        elif keyword == "launch_url":
            self.keywords.launch_url(value)
        elif keyword == "click":
            self.keywords.click(locator)
        elif keyword == "verify_text":
            self.keywords.verify_text(locator, value)
        elif keyword == "enter_text":
            self.keywords.enter_text(locator, value)
        else:
            raise Exception(f"Invalid Keyword: {keyword}")
        