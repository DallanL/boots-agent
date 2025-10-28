from google.genai import types


def end_task(message="Task Complete", **kwargs):
    print(kwargs)
    print(f"{message}")
    return False


schema_end_task = types.FunctionDeclaration(
    name="end_task",
    description="Ends the task because there is nothing else that needs to be done to complete the initial task or any subsequent tasks.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "message": types.Schema(
                type=types.Type.STRING,
                description="Final message to the user, useful for any ancilary information that they may need regarding the work that has been completed. If empty will just inform the user that the task has been completed",
            ),
        },
    ),
)
