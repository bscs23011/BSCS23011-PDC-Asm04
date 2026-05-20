from circuit_breaker import CircuitBreaker
import time

def fake_broken_llm(prompt):
    raise Exception("LLM timeout!")

def fake_working_llm(prompt):
    return "AI response success"

breaker = CircuitBreaker(
    failure_threshold=3,
    recovery_timeout=5
)

print("=== CIRCUIT BREAKER TEST ===")

# cause failures
for i in range(4):

    try:
        breaker.call(fake_broken_llm, "hello")

    except Exception as e:
        print(f"Call {i+1} failed")
        print(f"Error: {e}")
        print(f"State: {breaker.state}")
        print()

print("Waiting for recovery...")
time.sleep(6)

try:
    result = breaker.call(fake_working_llm, "hello")

    print("Recovery successful!")
    print("Result:", result)
    print("State:", breaker.state)

except Exception as e:
    print(e)