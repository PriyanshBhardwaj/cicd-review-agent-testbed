"""
src/payments/payment_processor.py

Payment processing module.

NOTE: Intentionally written with code quality issues
for Phase 4 (code quality testing) of the cicd-review-agent-testbed.

Planted issues:
  1. God function — does too many things, high cyclomatic complexity
  2. Bad variable naming (x, y, temp, data2, flag1)
  3. Copy-pasted logic (DRY violation)
  4. No docstrings on most functions
  5. Magic numbers with no explanation
  6. Deeply nested conditionals
"""

import time


# No docstring, bad naming throughout
def p(x, y, z, flag1, flag2, data2):
    result = 0
    temp = 0
    if flag1:
        if x > 0:
            if y > 0:
                if z == "credit":
                    temp = x * 0.029 + 0.30   # magic numbers, no explanation
                    if x > 10000:
                        temp = x * 0.022 + 0.30
                        if flag2:
                            temp = x * 0.019 + 0.30
                    result = x - temp
                elif z == "debit":
                    temp = x * 0.015 + 0.10
                    if x > 10000:
                        temp = x * 0.012 + 0.10
                        if flag2:
                            temp = x * 0.010 + 0.10
                    result = x - temp
                elif z == "paypal":
                    temp = x * 0.034 + 0.30
                    if x > 10000:
                        temp = x * 0.028 + 0.30
                        if flag2:
                            temp = x * 0.025 + 0.30
                    result = x - temp
                else:
                    return -1
            else:
                return -1
        else:
            return -1
    else:
        return -1

    # Copy-paste of the same logging logic repeated
    print("Payment processed: " + str(result))
    time.sleep(0.1)
    data2.append({"amount": x, "fee": temp, "net": result, "ts": time.time()})

    return result


# DUPLICATION: almost identical to p() above, just for refunds
def r(x, y, z, flag1, flag2, data2):
    result = 0
    temp = 0
    if flag1:
        if x > 0:
            if y > 0:
                if z == "credit":
                    temp = x * 0.029 + 0.30
                    if x > 10000:
                        temp = x * 0.022 + 0.30
                        if flag2:
                            temp = x * 0.019 + 0.30
                    result = x - temp
                elif z == "debit":
                    temp = x * 0.015 + 0.10
                    if x > 10000:
                        temp = x * 0.012 + 0.10
                        if flag2:
                            temp = x * 0.010 + 0.10
                    result = x - temp
                else:
                    return -1
            else:
                return -1
        else:
            return -1
    else:
        return -1

    print("Refund processed: " + str(result))
    time.sleep(0.1)
    data2.append({"amount": x, "fee": temp, "net": result, "ts": time.time()})

    return result


def v(a, b, c):
    # No docstring. What does this validate?
    if a == None:
        return False
    if b == None:
        return False
    if c == None:
        return False
    if a < 0:
        return False
    if a > 999999:
        return False
    if len(str(b)) != 16:
        return False
    if len(str(c)) != 3:
        return False
    return True


def calc(x, tp):
    # Ambiguous name, magic numbers, no docs
    if tp == 1:
        return x * 0.029 + 0.30
    elif tp == 2:
        return x * 0.015 + 0.10
    elif tp == 3:
        return x * 0.034 + 0.30
    return 0
