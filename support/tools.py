# Tools are nothing but the function to which agent is calling them depending on the request
# of the user , Suppose if user want to find his order details then our AI support agent will 
# call the get_order_detail() to fetch the required data.

# Depending on our need we will create as many tools, we required.
from orders.models import Order ,RefundRequest
from django.utils import timezone
from .tracking_data import DELIVERY_DATA

# get_order_details() tool.
def get_order_details(order_id):
    try:
        order = Order.objects.get(id=order_id)
        return {
            "order_id":order.id,
            "product_name":order.product_name,
            "amount": str(order.amount),
            "status":order.status,
            "carrier":order.carrier,
            "tracking_number":order.tracking_number,
            "delivery_address":order.delivery,
            "ordered_on":order.created_at.strftime("%d %b %Y"),
            "days_since_order": (timezone.now()-order.created_at).days,
        }
    except Order.DoesNotExist:
        return {"error":f"Order #{order_id} not found."}

# get_refund_history()
def get_refund_history(user_id):
    refunds = RefundRequest.objects.filter(user_id =user_id).order_by("-created_at")

    history = []
    for refund in refunds:
        history.append({
            "order_id":refund.order.id, # In our RefundRequest model we have order as a foreign key to order model.
            "product":refund.order.product_name,
            "reason":refund.reason,
            "status":refund.status,
            "requested_on":refund.created_at.strftime("%d %b %Y"),
        })
    return {
        "total_refund_requests":len(history),
        "history":history,
    }

# Create one function for checking the deliver status.
def check_delivery_status(tracking_number,carrier):
    default_response = {
        "status": "Unknown",
        "last_location": "Tracking info unavailable",
        "last_update": "NA",
        "estimated_delivery": "Contact carrier directly",
        "delay_reason": "No update from carrier",
    },
    result = DELIVERY_DATA.get(tracking_number,default_response) # based on tracking number it will fetch delivery data.
    result["tracking_number"]=tracking_number
    result["carrier"]=carrier
    return result
