from google.genai import types


def ask_user_for_input(question, **kwargs):
    print(kwargs)
    response = input(f"Model has a question: {question}\n")
    return response


schema_ask_user_for_input = types.FunctionDeclaration(
    name="ask_user_for_input",
    description="Asks the user for input or clarification on something.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "question": types.Schema(
                type=types.Type.STRING,
                description="Question to ask the user, be clear in what is needed.",
            ),
        },
    ),
)
