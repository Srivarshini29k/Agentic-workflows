from google import genai

# Initialize Gemini client
client = genai.Client(api_key="")

# Select the Gemini model
MODEL = "gemini-3.5-flash-lite"

print("Customer Support Router Initialized!")

def route_query(user_query):

    prompt = f"""
    You are a routing system for an e-commerce customer support application.

    Classify the customer's query into exactly ONE of these categories:

    ORDER:
    Questions about order tracking, delivery, cancellation, or order status.

    PAYMENT:
    Questions about payments, failed transactions, refunds, or billing.

    SUPPORT:
    Questions about account issues, login problems, complaints, or general assistance.

    Customer Query: {user_query}

    Return ONLY one category:
    ORDER, PAYMENT, or SUPPORT.
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    category = response.text.strip().upper()

    return category


def order_agent(user_query):

    prompt = f"""
    You are an Order Support Agent for an e-commerce platform.

    Your responsibilities are:
    - Track customer orders.
    - Help with delivery delays.
    - Assist with order cancellations.
    - Answer order status questions.

    Respond politely and clearly to the customer.

    Customer Query: {user_query}
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text



def payment_agent(user_query):

    prompt = f"""
    You are a Payment Support Agent for an e-commerce platform.

    Your responsibilities are:
    - Help customers with failed payments.
    - Explain refund procedures and refund status.
    - Assist with duplicate transactions.
    - Handle billing-related queries.

    Respond politely and clearly.
    Do not claim that a payment or refund has actually
    been processed or verified.

    Customer Query: {user_query}
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text


def support_agent(user_query):

    prompt = f"""
    You are a Customer Support Agent for an e-commerce platform.

    Your responsibilities are:
    - Help customers with login problems.
    - Assist with account-related issues.
    - Handle customer complaints.
    - Provide general assistance.

    Respond politely, professionally, and clearly.
    Give practical suggestions wherever possible.
    Do not claim to have accessed or changed the customer's account.

    Customer Query: {user_query}
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text


user_query = input("Enter your customer query: ")

category = route_query(user_query)

print("\nSelected Agent:", category)


if category == "ORDER":
    result = order_agent(user_query)
    print("\nOrder Agent Response:")
    print(result)

elif category == "PAYMENT":
    result = payment_agent(user_query)
    print("\nPayment Agent Response:")
    print(result)

elif category == "SUPPORT":
    result = support_agent(user_query)
    print("\nSupport Agent Response:")
    print(result)

else:
    print("Unable to identify the appropriate agent.")
