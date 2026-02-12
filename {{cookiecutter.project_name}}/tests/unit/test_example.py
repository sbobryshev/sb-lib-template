from {{cookiecutter.project_name.lower().replace('-', '_')}}.example import example_func


def test_example_func() -> None:
    assert example_func() == "example-func-result"
