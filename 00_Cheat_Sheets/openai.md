on reponses from api call, I can use:

- response.model_dump_json(indent=2)

it shows me more info about the response in a json format

- it only work with the sdk of open ai
- and with from openai import OpenAI
- it work because of pydantic

otherwise, I can use json.dumps(reponse, indent=2)
this can be use for anthropic or others
