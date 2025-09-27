from state import SystemState


def route_after_input(state: SystemState) -> str:
    """Маршрутизация после ввода пользователя"""
    if not state.get("should_continue", True):
        return "end"
    
    if state.get("current_user_input"):
        return "classify"
    
    return "get_input"  # Если пустой ввод, запрашиваем заново


def route_after_classification(state: SystemState) -> str:
    """Маршрутизация после классификации"""
    message_type = state.get("message_type", "question")
    
    if message_type == "review":
        return "analyze_review"  # → JSON анализ
    else:
        return "answer_question"  # → обычный чат


def route_continue(state: SystemState) -> str:
    """Проверка продолжения работы"""
    return "get_input" if state.get("should_continue", True) else "end"
