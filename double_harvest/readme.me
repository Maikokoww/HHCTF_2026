## Double Harvest
Sean's island is full of wonders, but not everything growing here is meant to be harvested.

During your exploration, you discover that Sean has been experimenting with some rather unusual plants. His latest creation is said to produce twice the harvest of any ordinary plant, making it the pride of his botanical collection.

However, something seems off. Sean has become increasingly protective of his experiments, and rumours suggest that the island's harvesting system doesn't always behave as intended.

You manage to gain access to the system responsible for managing the harvests. At first glance, everything seems perfectly normal. But perhaps, with the right timing, you could make the system do more than it was designed to.

Can you take advantage of Sean's little experiment and reap more than you're supposed to?

### Creating the Challenge
1. Setting up the Web Application
The challenge was built using Flask, with a web application that allows authenticated users to redeem a coupon in exchange for credits.

The /redeem endpoint is responsible for handling coupon redemption. Under normal circumstances, a coupon should only be redeemable once.

2. Introducing the Race Condition
To introduce the vulnerability, an intentional race condition was implemented in the redemption logic.

The application first checks whether the coupon has already been used:

```
if game["coupon_used"]:
    return render_template(
        "dashboard.html",
        message="Coupon already used."
    )
```

A short delay is then introduced:

```
time.sleep(0.05)
```

This simulates a slow operation, such as a database query, an external API request, or a transaction.

The problem is that the application checks the coupon status before completing the redemption process, without properly synchronizing concurrent requests.

This creates a race condition window: multiple requests can potentially pass the initial check before the coupon is marked as used.

As a result, the same coupon can be redeemed multiple times, allowing users to obtain more credits than intended.

3. Flag Retrieval
The flag is displayed once the player successfully exploits the redemption logic and reaches the required winning condition.

### Resolving the Challenge
1. Understanding the Vulnerability
After inspecting the web application, we identify that the /redeem endpoint is vulnerable to a race condition.

The coupon is intended to be used only once, but the application does not properly handle simultaneous requests.

2. Identifying the Session
Since the endpoint requires authentication, we first need to obtain the session cookie by logging into the application.

This session cookie allows us to interact with the redemption endpoint as an authenticated user.

3. Exploiting the Race Condition
Instead of sending redemption requests sequentially, we need to send multiple requests concurrently.

By doing so, we increase the likelihood that both requests will pass the coupon validation check before either one completes the redemption process.

This allows the coupon to be redeemed more than once.

4. Retrieving the Flag
After successfully triggering the race condition, we obtain additional credits and satisfy the application's winning condition.

The flag is then revealed on the dashboard.
