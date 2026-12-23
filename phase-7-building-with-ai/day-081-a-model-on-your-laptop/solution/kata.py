from openai import OpenAI


def model_names(client: OpenAI) -> list[str]:
    """Return the names (ids) of the models this service offers, in alphabetical order."""
    return sorted(model.id for model in client.models.list())


if __name__ == "__main__":
    from ask import connect

    for name in model_names(connect()[0]):
        print(name)
