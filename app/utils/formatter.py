from app.models.response_models import CodeAnalysisResponse

def format_response(mode: str, raw_output: str) -> CodeAnalysisResponse:
    explanation = raw_output.strip()

    diagram = None
    if mode == "workflow":
        diagram = f"```mermaid\n{raw_output}\n```"
    elif mode == "neural":
        diagram = f"Neural Network Diagram Representation:\n{raw_output}"

    return CodeAnalysisResponse(explanation=explanation, diagram=diagram)