# Day 4 Learn
# Topic: Functions as first-class objects
# Study Task: Real Python — "Functions are First-Class Objects". 30 min.


def msg(name):
    return f"hello {name}"


def fun1(fun2, name):
    return fun2(name)


print(fun1(msg, "alex"))


def dub(n):
    return n * 8


def kel(x1, n):
    return x1(n)


print(kel(dub, 31))


def aa():
    def ab():
        x = "great condition"
        return x

    return ab


ac = aa()
print(ac())


def add(a, b):
    return a + b


def sub(a, b):
    return a - b


d = {"add": add, "sub": sub}
print(d["add"](5, 23))
print(d["sub"](67, 7))

# Question 1 — Payment Retry System

# Write a function:
#     create_retry_handler(max_retries, retry_condition_fn)

# It should RETURN another function:
#     process_payment(payment_attempts)

# payment_attempts is a list of tuples:
#     (status, error_code)

# Rules:
# 1. If status == "success", return "Payment Success"
# 2. If status == "failed", call retry_condition_fn(error_code)
# 3. Retry only if retry_condition_fn returns True
# 4. Stop if retries exceed max_retries

# Return one of:
#     "Payment Success"
#     "Retry Limit Exceeded"
#     "Payment Failed Permanently"

# Expected Input:
# attempts = [("failed", "NETWORK_ERROR"), ("failed", "TIMEOUT"), ("success", None)]

# Expected Output:
# Payment Success


def retryable_errors(error_code):
    retry_errors = ["NETWORK_ERROR", "TIMEOUT"]
    return error_code in retry_errors


def create_retry_handler(max_retries, retry_condition_fn):

    def process_payment(payment_attempts):

        retries = 0

        for status, error_code in payment_attempts:

            if status == "success":
                return "Payment Success"

            if status == "failed":

                should_retry = retry_condition_fn(error_code)

                if should_retry:

                    retries += 1

                    if retries > max_retries:
                        return "Retry Limit Exceeded"

                else:
                    return "Payment Failed Permanently"

        return "Payment Failed"

    return process_payment


attempts = [("failed", "NETWORK_ERROR"), ("failed", "TIMEOUT"), ("success", None)]

handler = create_retry_handler(3, retryable_errors)

print(handler(attempts))


# Question 2 — Log Processing Pipeline

# Write a function:
#     build_log_pipeline(filter_fn, transform_fn, aggregate_fn)
#
# It should RETURN another function:
#     process_logs(logs)
#
# logs is a list of dictionaries.
#
# Rules:
# 1. Filter logs using filter_fn
# 2. Transform remaining logs using transform_fn
# 3. Pass transformed logs into aggregate_fn
# 4. Return final aggregated result

# Expected Input:
# logs = [
#     {"service": "auth", "status": 500, "response_time": 320},
#     {"service": "payment", "status": 200, "response_time": 120},
#     {"service": "auth", "status": 503, "response_time": 410},
# ]

# Example behavior:
# filter_fn -> keep status >= 500
# transform_fn -> add "slow": True if response_time > 300
# aggregate_fn -> count slow logs

# Expected Output:
# 2




# Question 3 — API Role Middleware

# Write a function:
#     require_roles(allowed_roles, audit_fn)
#
# It should RETURN another function:
#     wrapper(api_function)
#
# wrapper should RETURN:
#     secured_function(user, request_data)
#
# Rules:
# 1. If user's role not in allowed_roles:
#       call audit_fn(...)
#       return "Access Denied"
#
# 2. If authorized:
#       call audit_fn(...)
#       execute api_function
#       return its result

# Expected Input:
# user = {"username": "sarah", "role": "finance-manager"}

# request_data = {"amount": 5000}

# Expected Output:
# Transfer Approved
