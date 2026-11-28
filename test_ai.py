from ai_analyzer import analyze_with_ai

logs = """
192.168.1.10 LOGIN_FAILED
192.168.1.10 LOGIN_FAILED
192.168.1.10 LOGIN_FAILED
"""

print(analyze_with_ai(logs))

