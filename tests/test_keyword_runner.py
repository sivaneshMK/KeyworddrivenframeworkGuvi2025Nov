from utils.csv_reader import read_test_steps
from utils.keyword_executor import KeywordExecutor


def test_search_content():
    path = "C:\\Users\\sivan\\PycharmProjects\\Flipkart\\data\\test_steps.csv"
    steps = read_test_steps(path, "test_user_can_search_product")
    executor = KeywordExecutor()
    for step in steps:
        executor.execute(step)